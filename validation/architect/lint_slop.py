#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

STOP = {
    "the", "a", "an", "and", "or", "to", "of", "in", "for", "is", "are",
    "with", "that", "this", "which", "what", "how", "should", "would", "could",
}
ABS_RE = re.compile(
    r"\b(always|never|obviously|simply|just|guarantee[sd]?|impossible|only)\b",
    re.I,
)
META_OPTION_RE = re.compile(
    r"\b(all|none) of the above\b|\bboth\s+[a-e]\s+and\s+[a-e]\b",
    re.I,
)
SELECT_RE = re.compile(r"\(\s*select\s+\d+\s*\.?\s*\)", re.I)


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def words(text):
    return re.findall(r"[a-z0-9]+", (text or "").lower())


def normalized(text):
    return " ".join(words(text))


def content_words(text):
    return {w for w in words(text) if len(w) > 2 and w not in STOP}


def similarity(a, b):
    left = content_words(a)
    right = content_words(b)
    return len(left & right) / len(left | right) if left and right else 0.0


def full_stem(q):
    return ((q.get("situation") or "") + " " + (q.get("question") or "")).strip()


def leadin_key(q, width=8):
    lead = SELECT_RE.sub("", q.get("question") or "")
    return " ".join(words(lead)[:width])


def single_choice(q):
    return int(q.get("select", 1) or 1) == 1 and sum(
        bool(o.get("correct")) for o in q.get("options", [])
    ) == 1


def add_queue(queue, qid, reason, severity="review"):
    queue.append({"id": qid, "severity": severity, "reason": reason})


def audit(name, questions):
    findings = []
    warnings = []
    queue = []
    metrics = {}

    option_starts = Counter()
    explanation_starts = Counter()
    leadins = defaultdict(list)
    stem_ids = defaultdict(list)
    absolute_wrong = 0
    absolute_correct = 0
    lexical_giveaway = 0
    correct_lens = []
    wrong_lens = []
    meta_option_items = []

    single = [q for q in questions if single_choice(q)]
    position = Counter()
    longest_correct = 0
    shortest_correct = 0
    length_outliers = []

    for q in questions:
        qid = q.get("id", "<missing-id>")
        stem = full_stem(q)
        stem_ids[normalized(stem)].append(qid)
        leadins[leadin_key(q)].append(qid)

        sims = []
        for option in q.get("options", []):
            text = option.get("text", "")
            explanation = option.get("explanation", "")
            option_starts[" ".join(words(text)[:5])] += 1
            explanation_starts[" ".join(words(explanation)[:5])] += 1
            if option.get("correct"):
                correct_lens.append(len(words(text)))
            else:
                wrong_lens.append(len(words(text)))
            if ABS_RE.search(text):
                if option.get("correct"):
                    absolute_correct += 1
                else:
                    absolute_wrong += 1
            sims.append((similarity(stem, text), bool(option.get("correct"))))

        option_blob = " ".join(o.get("text", "") for o in q.get("options", []))
        if META_OPTION_RE.search(option_blob):
            meta_option_items.append(qid)

        if sims:
            best_correct = max((s for s, correct in sims if correct), default=0.0)
            best_wrong = max((s for s, correct in sims if not correct), default=0.0)
            if best_correct >= 0.42 and best_correct - best_wrong >= 0.18:
                lexical_giveaway += 1
                add_queue(
                    queue,
                    qid,
                    "Correct option has unusually strong lexical overlap with the stem.",
                )

        if single_choice(q):
            options = q.get("options", [])
            correct_index = next(
                i for i, option in enumerate(options) if option.get("correct")
            )
            correct = options[correct_index]
            position[correct.get("letter", str(correct_index))] += 1
            lengths = [len(words(o.get("text", ""))) for o in options]
            correct_len = lengths[correct_index]
            wrong_lengths = [
                lengths[i]
                for i, option in enumerate(options)
                if not option.get("correct")
            ]
            if correct_len == max(lengths):
                longest_correct += 1
            if correct_len == min(lengths):
                shortest_correct += 1
            if wrong_lengths:
                median_wrong = statistics.median(wrong_lengths)
                if (
                    correct_len >= median_wrong * 1.60
                    and correct_len - median_wrong >= 8
                ):
                    length_outliers.append(qid)
                    add_queue(
                        queue,
                        qid,
                        "Correct option is a strong length outlier versus distractors.",
                    )

    repeated_options = [
        (opening, count)
        for opening, count in option_starts.items()
        if opening and count >= 6
    ]
    repeated_explanations = [
        (opening, count)
        for opening, count in explanation_starts.items()
        if opening and count >= 10
    ]
    duplicate_stems = {
        stem: ids
        for stem, ids in stem_ids.items()
        if stem and len(ids) > 1
    }
    repeated_leadins = sorted(
        (
            {"opening": opening, "count": len(ids), "ids": ids}
            for opening, ids in leadins.items()
            if opening and len(ids) >= 5
        ),
        key=lambda item: (-item["count"], item["opening"]),
    )

    if repeated_options:
        findings.append(
            f"{name}: repeated option openings >=6: {repeated_options[:10]}"
        )
    if repeated_explanations:
        findings.append(
            f"{name}: repeated rationale openings >=10: "
            f"{repeated_explanations[:10]}"
        )
    if duplicate_stems:
        findings.append(
            f"{name}: exact normalized duplicate stems: "
            f"{list(duplicate_stems.values())[:10]}"
        )
    if meta_option_items:
        findings.append(
            f"{name}: meta-answer options such as 'all/none of the above': "
            f"{meta_option_items[:20]}"
        )
    if lexical_giveaway > max(3, round(len(questions) * 0.02)):
        findings.append(
            f"{name}: {lexical_giveaway} stems strongly lexical-cue the correct option."
        )

    total_abs = absolute_correct + absolute_wrong
    if total_abs >= 10:
        correct_abs_rate = absolute_correct / max(1, len(correct_lens))
        wrong_abs_rate = absolute_wrong / max(1, len(wrong_lens))
        if (
            wrong_abs_rate >= correct_abs_rate * 2.5
            and wrong_abs_rate - correct_abs_rate >= 0.08
        ):
            findings.append(
                f"{name}: absolute-word cue is asymmetric after option-count "
                f"normalization ({wrong_abs_rate:.1%} wrong vs "
                f"{correct_abs_rate:.1%} correct)."
            )
    else:
        correct_abs_rate = 0.0
        wrong_abs_rate = 0.0

    mean_ratio = (
        statistics.mean(correct_lens) / max(1, statistics.mean(wrong_lens))
        if correct_lens and wrong_lens
        else 1.0
    )
    if mean_ratio > 1.25 or mean_ratio < 0.80:
        findings.append(
            f"{name}: mean correct/wrong option length ratio {mean_ratio:.2f}."
        )

    single_count = len(single)
    longest_rate = longest_correct / max(1, single_count)
    shortest_rate = shortest_correct / max(1, single_count)
    if longest_rate > 0.45:
        warnings.append(
            f"{name}: correct answer is the longest option in "
            f"{longest_rate:.1%} of single-choice items."
        )
    if len(length_outliers) > max(10, round(single_count * 0.05)):
        findings.append(
            f"{name}: {len(length_outliers)} single-choice items have a strong "
            "correct-answer length outlier."
        )

    if position and single_count >= 40:
        rates = [count / single_count for count in position.values()]
        if max(rates) - min(rates) > 0.12:
            findings.append(
                f"{name}: answer-position distribution is strongly imbalanced: "
                f"{dict(position)}"
            )

    for repeated in repeated_leadins:
        if repeated["count"] >= 10:
            findings.append(
                f"{name}: lead-in template repeated {repeated['count']} times: "
                f"{repeated['opening']!r}"
            )
        else:
            warnings.append(
                f"{name}: review repeated lead-in ({repeated['count']}x): "
                f"{repeated['opening']!r}"
            )
            for qid in repeated["ids"]:
                add_queue(
                    queue,
                    qid,
                    f"Repeated lead-in template: {repeated['opening']!r}.",
                )

    if longest_rate > 0.40:
        warnings.append(
            f"{name}: longest-option rate is above 40%; inspect length-cue queue "
            "rather than teaching learners to use option length."
        )

    deduped_queue = []
    seen = set()
    for item in queue:
        key = (item["id"], item["reason"])
        if key not in seen:
            seen.add(key)
            deduped_queue.append(item)

    metrics.update({
        "questions": len(questions),
        "single_choice_questions": single_count,
        "repeated_option_openings": repeated_options[:20],
        "repeated_rationale_openings": repeated_explanations[:20],
        "repeated_leadins": repeated_leadins[:20],
        "exact_duplicate_stem_groups": list(duplicate_stems.values())[:20],
        "lexical_giveaway_items": lexical_giveaway,
        "absolute_word_wrong": absolute_wrong,
        "absolute_word_correct": absolute_correct,
        "absolute_word_wrong_rate": round(wrong_abs_rate, 4),
        "absolute_word_correct_rate": round(correct_abs_rate, 4),
        "correct_wrong_mean_length_ratio": round(mean_ratio, 3),
        "correct_is_longest_rate": round(longest_rate, 4),
        "correct_is_shortest_rate": round(shortest_rate, 4),
        "strong_correct_length_outliers": length_outliers,
        "answer_position_counts": dict(position),
        "meta_option_items": meta_option_items,
        "review_queue_size": len(deduped_queue),
    })
    return findings, warnings, deduped_queue, metrics


def main():
    tracks = {
        "Foundation": load("ccaf/data/imported_en.json")
        + load("ccaf/data/multi_en.json"),
        "Professional": load("ccap/data/questions.json"),
    }

    all_findings = []
    output = {}
    for name, questions in tracks.items():
        findings, warnings, queue, metrics = audit(name, questions)
        all_findings.extend(findings)
        output[name] = {
            "findings": findings,
            "warnings": warnings,
            "review_queue": queue,
            "metrics": metrics,
        }

    status = "FAIL" if all_findings else "PASS"
    path = ROOT / "validation/architect/reports/anti-slop.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"status": status, "tracks": output}, indent=2) + "\n",
        encoding="utf-8",
    )

    print(status, "anti-slop")
    for finding in all_findings:
        print("-", finding)
    for name, result in output.items():
        if result["warnings"]:
            print(f"{name}: {len(result['warnings'])} warning(s), "
                  f"{len(result['review_queue'])} queued item(s)")
            for warning in result["warnings"][:8]:
                print("  review:", warning)
    return 1 if all_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

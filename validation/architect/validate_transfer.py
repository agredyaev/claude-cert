#!/usr/bin/env python3
"""Fifth Architect validator battery: transferability / exam-portability stress gates.

Validators 31-40 attack whether a learner can pass unseen Architect questions by
memorizing question wording, answer fragments, distractor templates, or stage
labels instead of applying scenario constraints. They also check that Foundation
-> Professional remains a genuine reasoning progression and that readiness items
are supported by training without being copies of it.

These are deterministic regression heuristics, not psychometric equivalence
claims.
"""
from __future__ import annotations

import itertools
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT_DIR = ROOT / "validation" / "architect" / "transfer-reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

STOP = set("""
the a an and or to of in for is are was were be been with that this which what how
when where why who your their its from by as at on into than then so if can could
would should use using used team teams system systems application applications
claude agent agents architect architecture approach solution option choose select
best most appropriate following based needs need wants want must
""".split())

CONSTRAINTS = {
    "cost": re.compile(r"\b(cost|budget|cheap|cheaper|expensive|token spend|spend|price)\w*\b", re.I),
    "latency": re.compile(r"\b(latency|fast|faster|response time|real[- ]?time|interactive|deadline|seconds?|milliseconds?)\b", re.I),
    "quality": re.compile(r"\b(quality|accuracy|accurate|correctness|reliable|reliability|recall|precision|false positive|false negative)\w*\b", re.I),
    "control": re.compile(r"\b(safety|secure|security|permission|authorization|compliance|legal|policy|irreversible|approval|least privilege|deny|allowlist)\w*\b", re.I),
    "provenance": re.compile(r"\b(provenance|citation|source passage|trace|audit|evidence|grounded|grounding)\w*\b", re.I),
    "autonomy": re.compile(r"\b(autonom|automat|dynamic|orchestrat|agent team|delegat|subagent|worker)\w*\b", re.I),
    "simplicity": re.compile(r"\b(simple|simpler|minimum|minimal|fixed|deterministic|operational complexity|maintenance|maintainable)\w*\b", re.I),
    "scale": re.compile(r"\b(scale|scaling|hundreds|thousands|high volume|volume|throughput|concurrent|parallel|batch)\w*\b", re.I),
    "freshness": re.compile(r"\b(fresh|freshness|current|recent|latest|stale|cache|ttl|expiry|expiration)\w*\b", re.I),
    "context": re.compile(r"\b(context|context window|noise|isolation|isolated|history|transcript|token limit)\w*\b", re.I),
    "interoperability": re.compile(r"\b(interoperab|portable|vendor|standard|protocol|mcp|integration|cross[- ]?tool)\w*\b", re.I),
}

TENSION_PAIRS = {
    tuple(sorted(x)) for x in [
        ("cost", "quality"),
        ("cost", "latency"),
        ("latency", "quality"),
        ("autonomy", "control"),
        ("context", "control"),
        ("interoperability", "control"),
        ("autonomy", "simplicity"),
        ("freshness", "cost"),
        ("freshness", "latency"),
        ("context", "quality"),
        ("context", "cost"),
        ("scale", "simplicity"),
        ("interoperability", "simplicity"),
        ("provenance", "latency"),
    ]
}

STAGE_PAT = re.compile(
    r"\b(first|next|before|after|initial|initially|minimum change|smallest change|"
    r"root cause|check first|diagnos|least disruptive|most direct fix)\b",
    re.I,
)
STAGE_EXPLANATION_PAT = re.compile(
    r"\b(first|next|before|after|later|earlier|premature|stage|step|sequence|"
    r"root cause|symptom|underlying|direct fix|minimum|smallest)\b",
    re.I,
)
POSITIONAL_PAT = re.compile(
    r"\b(all of the above|none of the above|both [A-E](?: and|,)|"
    r"option [A-E]|choices? [A-E]|answer [A-E]|previous option|next option|"
    r"the above (?:option|choice|answers?)|above answers?)\b",
    re.I,
)
SYSTEM_PAT = re.compile(
    r"\b(stakeholder|governance|lifecycle|release|evaluation|monitor|observab|"
    r"ownership|owner|residual risk|trade[- ]?off|migration|rollout|feedback|"
    r"compliance|audit|production|multi[- ]?tenant|organization|enterprise)\w*\b",
    re.I,
)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def toks(text: str):
    return [
        x for x in re.findall(r"[a-z0-9][a-z0-9_-]*", (text or "").lower())
        if len(x) > 2 and x not in STOP
    ]


def keyset(q):
    c = q.get("correct")
    return set(c if isinstance(c, list) else [c])


def stem(q):
    return ((q.get("situation") or "") + " " + (q.get("question") or "")).strip()


def cosine(a: str, b: str):
    ca, cb = Counter(toks(a)), Counter(toks(b))
    keys = set(ca) | set(cb)
    den = math.sqrt(sum(v*v for v in ca.values())) * math.sqrt(sum(v*v for v in cb.values()))
    return sum(ca[k] * cb[k] for k in keys) / den if den else 0.0


def jaccard(a: str, b: str):
    aa, bb = set(toks(a)), set(toks(b))
    return len(aa & bb) / max(1, len(aa | bb))


def constraint_families(text: str):
    return {name for name, pat in CONSTRAINTS.items() if pat.search(text or "")}


def tension_pairs(text: str):
    fam = constraint_families(text)
    return sorted(pair for pair in TENSION_PAIRS if set(pair).issubset(fam))


def load_track(name: str):
    if name == "Foundation":
        full = load_json(ROOT / "ccaf/data/imported_en.json") + load_json(ROOT / "ccaf/data/multi_en.json")
        ready = load_json(ROOT / "ccaf/data/readiness_ids.json")
    else:
        full = load_json(ROOT / "ccap/data/questions.json")
        ready = load_json(ROOT / "ccap/data/readiness_ids.json")
    by_id = {q["id"]: q for q in full}
    forms = {f: [by_id[x] for x in meta["ids"] if x in by_id] for f, meta in ready["forms"].items()}
    held = {q["id"] for rows in forms.values() for q in rows}
    return {
        "name": name,
        "full": full,
        "train": [q for q in full if q["id"] not in held],
        "forms": forms,
        "held": held,
    }


TRACKS = {name: load_track(name) for name in ("Foundation", "Professional")}


def result(name, status, summary, findings=None, metrics=None):
    return {
        "validator": name,
        "status": status,
        "summary": summary,
        "findings": findings or [],
        "metrics": metrics or {},
    }


def random_baseline(rows):
    vals = [1 / max(1, len(q.get("options", []))) for q in rows]
    return statistics.mean(vals) if vals else 0.0


def v31_question_only_ablation_attack():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        hits = total = 0
        evaluated = []
        per_form = {}
        for form, rows in data["forms"].items():
            fh = ft = 0
            for q in rows:
                if not isinstance(q.get("correct"), str):
                    continue
                qt = q.get("question") or ""
                scores = [(cosine(qt, o.get("text") or ""), o["letter"]) for o in q.get("options", [])]
                if not scores or len({round(s, 8) for s, _ in scores}) == 1:
                    continue
                best = max(scores)[1]
                hit = int(best == q["correct"])
                fh += hit
                ft += 1
                evaluated.append(q)
            hits += fh
            total += ft
            per_form[form] = {"n": ft, "accuracy": round(fh / max(1, ft), 4)}
        acc = hits / max(1, total)
        base = random_baseline(evaluated)
        excess = acc - base
        if total >= 80 and excess > 0.10:
            findings.append(
                f"{name}: question-only attacker scores {acc:.1%} on {total} held-out singles "
                f"vs {base:.1%} random baseline (+{excess:.1%}); scenario facts are too often unnecessary."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "items": total,
            "accuracy": round(acc, 4),
            "random_baseline": round(base, 4),
            "excess": round(excess, 4),
            "ceiling_excess": 0.10,
            "per_form": per_form,
        }
    return result(
        "31-question-only-ablation-attack",
        status,
        "Removes the scenario and tries to recover held-out keys from question wording alone.",
        findings,
        metrics,
    )



def v32_correct_option_nearest_neighbor_attack():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        train_by_task = defaultdict(list)
        for q in data["train"]:
            if not isinstance(q.get("correct"), str):
                continue
            task = str(q.get("task_id"))
            for o in q.get("options", []):
                if o["letter"] == q["correct"]:
                    train_by_task[task].append((q["id"], o.get("text") or ""))

        total = shortcut_hits = high_conf_total = 0
        examples = []
        for rows in data["forms"].values():
            for q in rows:
                if not isinstance(q.get("correct"), str):
                    continue
                refs = train_by_task.get(str(q.get("task_id")), [])
                if len(refs) < 2:
                    continue
                scored = []
                for o in q.get("options", []):
                    best_score, best_ref = max(
                        ((cosine(o.get("text") or "", text), ref_id) for ref_id, text in refs),
                        default=(0.0, ""),
                    )
                    scored.append((best_score, o["letter"], best_ref))
                ranked = sorted(scored, reverse=True)
                if len(ranked) < 2:
                    continue
                total += 1
                top, second = ranked[0], ranked[1]
                # A real memorization shortcut requires a strong phrase-level
                # neighbor and separation from the other options. Tiny same-topic
                # cosine differences are not evidence of answer memorization.
                high_conf = top[0] >= 0.42 and top[0] - second[0] >= 0.07
                high_conf_total += int(high_conf)
                hit = high_conf and top[1] == q["correct"]
                shortcut_hits += int(hit)
                if hit and len(examples) < 30:
                    examples.append(
                        (q["id"], str(q.get("task_id")), top[1], top[2], round(top[0], 3), round(top[0]-second[0], 3))
                    )

        coverage = shortcut_hits / max(1, total)
        if total >= 80 and coverage > 0.08:
            findings.append(
                f"{name}: {shortcut_hits}/{total} held-out singles ({coverage:.1%}) can be solved by a "
                "high-confidence phrase match to a previously correct option; ceiling 8%."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "items": total,
            "high_confidence_predictions": high_conf_total,
            "shortcut_hits": shortcut_hits,
            "shortcut_coverage": round(coverage, 4),
            "ceiling": 0.08,
            "high_confidence_definition": "top same-task correct-option cosine >=0.42 and margin >=0.07",
            "examples": examples,
        }
    return result(
        "32-correct-option-nearest-neighbor-attack",
        status,
        "Looks specifically for strong phrase-level reuse that lets memorized correct-option wording solve unseen items.",
        findings,
        metrics,
    )



def v33_distractor_template_attack():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        wrong_by_task = defaultdict(list)
        for q in data["train"]:
            if not isinstance(q.get("correct"), str):
                continue
            task = str(q.get("task_id"))
            for o in q.get("options", []):
                if o["letter"] != q["correct"]:
                    wrong_by_task[task].append((q["id"], o.get("text") or ""))

        total = shortcut_hits = 0
        examples = []
        for rows in data["forms"].values():
            for q in rows:
                if not isinstance(q.get("correct"), str):
                    continue
                refs = wrong_by_task.get(str(q.get("task_id")), [])
                if len(refs) < 6:
                    continue
                similarities = {}
                refs_used = {}
                for o in q.get("options", []):
                    best_score, best_ref = max(
                        ((cosine(o.get("text") or "", text), ref_id) for ref_id, text in refs),
                        default=(0.0, ""),
                    )
                    similarities[o["letter"]] = best_score
                    refs_used[o["letter"]] = best_ref
                total += 1
                correct = q["correct"]
                wrong_scores = [v for letter, v in similarities.items() if letter != correct]
                if len(wrong_scores) < 3:
                    continue
                # Shortcut only counts when the distractors themselves strongly
                # resemble memorized wrong templates while the key does not.
                hit = (
                    similarities[correct] <= 0.20
                    and sum(v >= 0.30 for v in wrong_scores) >= 2
                    and statistics.median(wrong_scores) - similarities[correct] >= 0.10
                )
                shortcut_hits += int(hit)
                if hit and len(examples) < 30:
                    examples.append(
                        (
                            q["id"],
                            str(q.get("task_id")),
                            correct,
                            round(similarities[correct], 3),
                            [round(v, 3) for v in sorted(wrong_scores, reverse=True)],
                            refs_used,
                        )
                    )

        coverage = shortcut_hits / max(1, total)
        if total >= 80 and coverage > 0.08:
            findings.append(
                f"{name}: {shortcut_hits}/{total} held-out singles ({coverage:.1%}) expose the key by "
                "reusing strong same-objective distractor templates; ceiling 8%."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "items": total,
            "shortcut_hits": shortcut_hits,
            "shortcut_coverage": round(coverage, 4),
            "ceiling": 0.08,
            "definition": "key wrong-neighbor <=0.20; >=2 distractors >=0.30; median wrong-key margin >=0.10",
            "examples": examples,
        }
    return result(
        "33-distractor-template-attack",
        status,
        "Looks for repeated wrong-answer templates that reveal the unseen key without reading the scenario.",
        findings,
        metrics,
    )



def v34_tradeoff_tension_coverage():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        train = [q for q in data["train"] if isinstance(q.get("correct"), str)]
        train_with = [q for q in train if tension_pairs(stem(q))]
        pair_counts = Counter(pair for q in train for pair in tension_pairs(stem(q)))
        domain_counts = Counter(int(q.get("domain", 0)) for q in train_with)
        share = len(train_with) / max(1, len(train))

        if name == "Foundation":
            min_pairs = 8
            min_per_domain = 2
            min_per_form = 3
            # Foundation should expose multiple competing constraints across the
            # blueprint, but Professional is where trade-off density should rise.
            min_share = 0.075
        else:
            min_pairs = 10
            min_per_domain = 2
            min_per_form = 8
            min_share = 0.18

        form_metrics = {}
        for form, rows in data["forms"].items():
            singles = [q for q in rows if isinstance(q.get("correct"), str)]
            n = sum(bool(tension_pairs(stem(q))) for q in singles)
            form_metrics[form] = {"singles": len(singles), "tension_items": n, "share": round(n / max(1, len(singles)), 4)}
            if n < min_per_form:
                findings.append(
                    f"{name} readiness {form.upper()}: only {n} explicit competing-constraint items; floor {min_per_form}."
                )
                status = "FAIL"

        expected_domains = sorted({int(q.get("domain", 0)) for q in train})
        sparse_domains = [d for d in expected_domains if domain_counts.get(d, 0) < min_per_domain]
        if sparse_domains:
            findings.append(
                f"{name}: trade-off tension coverage is too sparse in domains {sparse_domains}; "
                f"need at least {min_per_domain} training items per domain."
            )
            status = "FAIL"
        if share < min_share:
            findings.append(
                f"{name}: only {share:.1%} of training singles exercise explicit competing constraints; floor {min_share:.1%}."
            )
            status = "FAIL"
        if len(pair_counts) < min_pairs:
            findings.append(
                f"{name}: only {len(pair_counts)} distinct trade-off tension families are exercised; floor {min_pairs}."
            )
            status = "FAIL"

        metrics[name.lower()] = {
            "training_singles": len(train),
            "training_tension_items": len(train_with),
            "training_share": round(share, 4),
            "distinct_tension_pairs": len(pair_counts),
            "domain_counts": dict(sorted(domain_counts.items())),
            "pair_counts": {" / ".join(k): v for k, v in pair_counts.most_common()},
            "forms": form_metrics,
            "floors": {
                "training_share": min_share,
                "distinct_pairs": min_pairs,
                "training_per_domain": min_per_domain,
                "readiness_items_per_form": min_per_form,
            },
        }
    return result(
        "34-tradeoff-tension-coverage",
        status,
        "Requires competing-constraint cases across every domain, with a deliberate density lift from Foundation to Professional.",
        findings,
        metrics,
    )



def v35_operator_hinge_realization():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        eligible = realized = 0
        weak = []
        for q in data["full"]:
            if not isinstance(q.get("correct"), str):
                continue
            if not STAGE_PAT.search((q.get("question") or "")):
                continue
            eligible += 1
            ks = keyset(q)
            wrong_exps = [
                o.get("explanation") or ""
                for o in q.get("options", [])
                if o["letter"] not in ks
            ]
            ok = any(STAGE_EXPLANATION_PAT.search(x) for x in wrong_exps)
            realized += int(ok)
            if not ok and len(weak) < 40:
                weak.append(q["id"])
        rate = realized / max(1, eligible)
        if eligible >= 20 and rate < 0.62:
            findings.append(
                f"{name}: only {realized}/{eligible} stage/root-cause/minimum-change items ({rate:.1%}) "
                "contain a distractor whose rationale explicitly explains the wrong stage or layer; floor 62%."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "eligible_items": eligible,
            "realized_items": realized,
            "rate": round(rate, 4),
            "floor": 0.62,
            "weak_sample": weak,
        }
    return result(
        "35-operator-hinge-realization",
        status,
        "Checks that FIRST/NEXT/root-cause/minimum-change operators change the decision rather than serving as decorative wording.",
        findings,
        metrics,
    )


def v36_rationale_scenario_grounding():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        correct_total = correct_grounded = 0
        wrong_total = wrong_grounded = 0
        bad_correct = []
        for q in data["full"]:
            situation_tokens = set(toks(q.get("situation") or ""))
            question_tokens = set(toks(q.get("question") or ""))
            scenario_tokens = situation_tokens - question_tokens
            if len(scenario_tokens) < 4:
                continue
            ks = keyset(q)
            for o in q.get("options", []):
                exp_tokens = set(toks(o.get("explanation") or ""))
                option_tokens = set(toks(o.get("text") or ""))
                # Strong grounding requires the explanation to reuse at least one
                # scenario-specific fact not already supplied by the option itself.
                grounded = bool((exp_tokens & scenario_tokens) - option_tokens)
                if o["letter"] in ks:
                    correct_total += 1
                    correct_grounded += int(grounded)
                    if not grounded and len(bad_correct) < 30:
                        bad_correct.append((q["id"], o["letter"]))
                else:
                    wrong_total += 1
                    wrong_grounded += int(grounded)
        c_rate = correct_grounded / max(1, correct_total)
        w_rate = wrong_grounded / max(1, wrong_total)
        if correct_total >= 200 and c_rate < 0.62:
            findings.append(f"{name}: only {c_rate:.1%} of correct-option rationales cite a scenario-specific fact beyond the option text; floor 62%.")
            status = "FAIL"
        if wrong_total >= 500 and w_rate < 0.38:
            findings.append(f"{name}: only {w_rate:.1%} of distractor rationales cite a scenario-specific fact beyond the option text; floor 38%.")
            status = "FAIL"
        metrics[name.lower()] = {
            "correct": {"n": correct_total, "grounded": correct_grounded, "rate": round(c_rate, 4), "floor": 0.62},
            "wrong": {"n": wrong_total, "grounded": wrong_grounded, "rate": round(w_rate, 4), "floor": 0.38},
            "weak_correct_sample": bad_correct,
        }
    return result(
        "36-rationale-scenario-grounding",
        status,
        "Requires explanations to connect the option to facts in the scenario instead of restating generic product or architecture facts.",
        findings,
        metrics,
    )


def v37_cross_track_near_duplicate_leakage():
    f = TRACKS["Foundation"]["full"]
    p = TRACKS["Professional"]["full"]
    findings, metrics, status = [], {}, "PASS"
    pairs = []
    # Compare by content-token candidate overlap first to keep the gate cheap.
    f_index = defaultdict(set)
    for i, q in enumerate(f):
        for t in set(toks(stem(q))):
            f_index[t].add(i)
    for pq in p:
        cand = Counter()
        pt = set(toks(stem(pq)))
        for t in pt:
            for i in f_index.get(t, ()):
                cand[i] += 1
        for i, common in cand.most_common(30):
            fq = f[i]
            if common < 5:
                continue
            cs = cosine(stem(fq), stem(pq))
            js = jaccard(stem(fq), stem(pq))
            if cs >= 0.80 or js >= 0.58:
                pairs.append((fq["id"], pq["id"], round(cs, 3), round(js, 3)))
    # Deduplicate pair list, then fail only on very high-confidence cross-track copies.
    pairs = sorted(set(pairs), key=lambda x: (-x[2], -x[3], x[0], x[1]))
    if len(pairs) > 3:
        findings.append(f"Foundation -> Professional contains {len(pairs)} high-confidence near-duplicate stems; ceiling 3.")
        status = "FAIL"
    metrics = {
        "foundation_items": len(f),
        "professional_items": len(p),
        "near_duplicate_pairs": len(pairs),
        "ceiling": 3,
        "pairs": pairs[:40],
    }
    return result(
        "37-cross-track-near-duplicate-leakage",
        status,
        "Prevents Professional from becoming a paraphrased replay of Foundation scenarios.",
        findings,
        metrics,
    )


def structural_complexity(q):
    s = stem(q)
    fam = len(constraint_families(s))
    tensions = len(tension_pairs(s))
    sys = len(set(SYSTEM_PAT.findall(s)))
    words = min(len(toks(s)), 80)
    stage = bool(STAGE_PAT.search(q.get("question") or ""))
    mr = isinstance(q.get("correct"), list)
    return (
        0.018 * words
        + 0.28 * min(fam, 5)
        + 0.40 * min(tensions, 2)
        + 0.18 * min(sys, 4)
        + 0.20 * stage
        + 0.35 * mr
    )


def v38_professional_structural_lift():
    findings, status = [], "PASS"
    metrics = {}
    f_scores = [structural_complexity(q) for q in TRACKS["Foundation"]["train"]]
    p_scores = [structural_complexity(q) for q in TRACKS["Professional"]["train"]]
    f_med, p_med = statistics.median(f_scores), statistics.median(p_scores)
    f_mean, p_mean = statistics.mean(f_scores), statistics.mean(p_scores)
    f_multi = sum(len(constraint_families(stem(q))) >= 2 for q in TRACKS["Foundation"]["train"]) / len(TRACKS["Foundation"]["train"])
    p_multi = sum(len(constraint_families(stem(q))) >= 2 for q in TRACKS["Professional"]["train"]) / len(TRACKS["Professional"]["train"])
    if p_med < f_med + 0.05:
        findings.append(f"Professional structural-complexity median {p_med:.3f} is not at least 0.05 above Foundation {f_med:.3f}.")
        status = "FAIL"
    if p_multi + 0.02 < f_multi:
        findings.append(f"Professional multi-constraint share {p_multi:.1%} is below Foundation {f_multi:.1%} by more than 2 pp.")
        status = "FAIL"
    metrics = {
        "foundation": {"median": round(f_med, 4), "mean": round(f_mean, 4), "multi_constraint_share": round(f_multi, 4)},
        "professional": {"median": round(p_med, 4), "mean": round(p_mean, 4), "multi_constraint_share": round(p_multi, 4)},
        "requirements": {"median_lift": 0.05, "multi_constraint_allowed_drop": 0.02},
    }
    return result(
        "38-professional-structural-lift",
        status,
        "Checks that the Foundation -> Professional route increases structural reasoning demand instead of merely changing topic labels.",
        findings,
        metrics,
    )


def v39_heldout_concept_supportability():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        train_by_task = defaultdict(list)
        for q in data["train"]:
            if isinstance(q.get("correct"), str):
                train_by_task[str(q.get("task_id"))].append(q)
        unsupported = []
        total = 0
        per_form = {}
        for form, rows in data["forms"].items():
            f_total = f_bad = 0
            for q in rows:
                if not isinstance(q.get("correct"), str):
                    continue
                refs = train_by_task.get(str(q.get("task_id")), [])
                if len(refs) < 2:
                    unsupported.append((q["id"], "insufficient same-task training", form))
                    f_bad += 1
                    f_total += 1
                    continue
                correct_text = next((o.get("text") or "" for o in q["options"] if o["letter"] == q["correct"]), "")
                support = []
                for r in refs:
                    r_correct = next((o.get("text") or "" for o in r["options"] if o["letter"] == r["correct"]), "")
                    scenario_sim = cosine(stem(q), stem(r))
                    answer_sim = cosine(correct_text, r_correct)
                    support.append((max(0.65 * answer_sim + 0.35 * scenario_sim, scenario_sim), r["id"]))
                best, ref_id = max(support, default=(0.0, ""))
                # Lower bound is intentionally modest: the held-out item should
                # be teachable from same-objective practice without being a copy.
                if best < 0.13:
                    unsupported.append((q["id"], ref_id, form, round(best, 3)))
                    f_bad += 1
                f_total += 1
            total += f_total
            per_form[form] = {"singles": f_total, "unsupported": f_bad, "rate": round(f_bad / max(1, f_total), 4)}
        bad_rate = len(unsupported) / max(1, total)
        if total >= 100 and bad_rate > 0.08:
            findings.append(f"{name}: {len(unsupported)}/{total} held-out singles ({bad_rate:.1%}) lack even modest same-objective training support; ceiling 8%.")
            status = "FAIL"
        metrics[name.lower()] = {
            "heldout_singles": total,
            "unsupported": len(unsupported),
            "unsupported_rate": round(bad_rate, 4),
            "ceiling": 0.08,
            "sample": unsupported[:40],
            "forms": per_form,
        }
    return result(
        "39-heldout-concept-supportability",
        status,
        "Checks that unseen readiness items are learnable from same-objective training while still requiring transfer.",
        findings,
        metrics,
    )


def v40_option_permutation_invariance():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        bad = []
        for q in data["full"]:
            fields = [q.get("question") or ""]
            fields.extend(o.get("text") or "" for o in q.get("options", []))
            fields.extend(o.get("explanation") or "" for o in q.get("options", []))
            hits = [m.group(0) for field in fields for m in POSITIONAL_PAT.finditer(field)]
            if hits:
                bad.append((q["id"], sorted(set(hits))))
        if bad:
            findings.append(f"{name}: {len(bad)} items contain answer-position references that can change meaning when options are shuffled.")
            status = "FAIL"
        metrics[name.lower()] = {"violations": len(bad), "items": bad[:60]}
    return result(
        "40-option-permutation-invariance",
        status,
        "Requires every item to remain semantically valid when answer options are reordered.",
        findings,
        metrics,
    )


VALIDATORS = [
    v31_question_only_ablation_attack,
    v32_correct_option_nearest_neighbor_attack,
    v33_distractor_template_attack,
    v34_tradeoff_tension_coverage,
    v35_operator_hinge_realization,
    v36_rationale_scenario_grounding,
    v37_cross_track_near_duplicate_leakage,
    v38_professional_structural_lift,
    v39_heldout_concept_supportability,
    v40_option_permutation_invariance,
]


def write_report(r):
    name = r["validator"]
    (REPORT_DIR / f"{name}.json").write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")
    lines = [f"# {name}", "", f"Status: **{r['status']}**", "", r["summary"], ""]
    if r["findings"]:
        lines += ["## Findings", ""] + [f"- {x}" for x in r["findings"]] + [""]
    lines += ["## Metrics", "", "~~~json", json.dumps(r["metrics"], indent=2), "~~~", ""]
    (REPORT_DIR / f"{name}.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    results = []
    for fn in VALIDATORS:
        r = fn()
        results.append(r)
        write_report(r)
        print(f"{r['status']:<5} {r['validator']}: {r['summary']}")
        for f in r["findings"][:6]:
            print(f"      - {f}")
    summary = {
        "validators": len(results),
        "pass": sum(r["status"] == "PASS" for r in results),
        "warn": sum(r["status"] == "WARN" for r in results),
        "fail": sum(r["status"] == "FAIL" for r in results),
        "results": [{"validator": r["validator"], "status": r["status"]} for r in results],
    }
    (REPORT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"\nTransfer stress: {summary['pass']}/{summary['validators']} PASS, {summary['fail']} FAIL")
    return 1 if summary["fail"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

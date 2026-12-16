#!/usr/bin/env python3
"""Seventh Architect validator battery: learnability / curriculum-transfer gates.

Validators 51-60 attack a different question from the previous batteries:
whether the corpus is actually teachable as a route from study -> practice ->
unseen readiness, rather than merely being internally valid as an assessment.

The gates cover objective-level training depth, assessment pressure, operator
variety, teaching-material completeness, feedback quality, rationale grounding,
feedback parroting, Foundation->Professional reasoning continuity, diverse
same-objective transfer support, and extreme objective-level difficulty cliffs.

These are deterministic curriculum regression heuristics, not psychometric
equivalence claims.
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
REPORT_DIR = ROOT / "validation" / "architect" / "learnability-reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

STOP = set("""
the a an and or to of in for is are was were be been with that this which what how
when where why who your their its from by as at on into than then so if can could
would should use using used team teams system systems application applications
claude agent agents architect architecture approach solution option choose select
best most appropriate following based needs need wants want must
""".split())

OPERATOR_PATTERNS = {
    "diagnosis": re.compile(r"\b(root cause|cause|why|most likely|diagnos|explains?)\b", re.I),
    "sequence": re.compile(r"\b(first|next|before|after|sequence|step)\b", re.I),
    "selection": re.compile(
        r"\b(best|most appropriate|most effective|recommend|which .* "
        r"(?:approach|design|pattern|strategy|tool|model|configuration|mechanism|architecture))\b",
        re.I,
    ),
    "behavior": re.compile(r"\b(what happens|how will|will .*|outcome|expect)\b", re.I),
    "fix": re.compile(r"\b(fix|change|should .* do|prevent|address|reduce|improve)\b", re.I),
    "justification": re.compile(r"\b(why|reason|principle|justif)\b", re.I),
}

RELATIONAL_RE = re.compile(
    r"\b(because|therefore|while|whereas|rather|instead|matches|fits|requires|"
    r"preserves|avoids|prevents|addresses|satisfies|conflicts|means|allows|"
    r"ensures|directly)\b",
    re.I,
)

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
SYSTEM_RE = re.compile(
    r"\b(stakeholder|governance|lifecycle|release|evaluation|monitor|observab|"
    r"ownership|owner|residual risk|trade[- ]?off|migration|rollout|feedback|"
    r"compliance|audit|production|multi[- ]?tenant|organization|enterprise)\w*\b",
    re.I,
)
OPERATOR_RE = re.compile(
    r"\b(first|next|before|after|root cause|diagnos|minimum|smallest|"
    r"guarantee|enforce|best|most appropriate|most effective|why|outcome)\b",
    re.I,
)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def toks(text: str):
    return [
        x for x in re.findall(r"[a-z0-9][a-z0-9_-]*", (text or "").lower())
        if len(x) > 2 and x not in STOP
    ]


def tokset(text: str):
    return set(toks(text))


def stem(q):
    return ((q.get("situation") or "") + " " + (q.get("question") or "")).strip()


def keyset(q):
    c = q.get("correct")
    return set(c if isinstance(c, list) else [c])


def word_count(text: str):
    return len(re.findall(r"[A-Za-z]+", text or ""))


def cosine(a: str, b: str):
    ca, cb = Counter(toks(a)), Counter(toks(b))
    keys = set(ca) | set(cb)
    den = math.sqrt(sum(v*v for v in ca.values())) * math.sqrt(sum(v*v for v in cb.values()))
    return sum(ca[k] * cb[k] for k in keys) / den if den else 0.0


def constraint_count(text: str):
    return sum(bool(p.search(text or "")) for p in CONSTRAINTS.values())


def structural_complexity(q):
    s = stem(q)
    words = min(len(toks(s)), 90)
    constraints = constraint_count(s)
    system = len(SYSTEM_RE.findall(s))
    op = bool(OPERATOR_RE.search(q.get("question") or ""))
    mr = isinstance(q.get("correct"), list)
    option_count = len(q.get("options", []))
    return (
        0.018 * words
        + 0.30 * min(constraints, 5)
        + 0.16 * min(system, 4)
        + 0.24 * op
        + 0.40 * mr
        + 0.05 * max(0, option_count - 4)
    )


def load_track(name: str):
    if name == "Foundation":
        full = load_json(ROOT / "ccaf/data/imported_en.json") + load_json(ROOT / "ccaf/data/multi_en.json")
        ready = load_json(ROOT / "ccaf/data/readiness_ids.json")
        code = "CCAR-F"
    else:
        full = load_json(ROOT / "ccap/data/questions.json")
        ready = load_json(ROOT / "ccap/data/readiness_ids.json")
        code = "CCAR-P"
    by_id = {q["id"]: q for q in full}
    forms = {
        f: [by_id[x] for x in meta.get("ids", []) if x in by_id]
        for f, meta in ready.get("forms", {}).items()
    }
    held = {q["id"] for rows in forms.values() for q in rows}
    return {
        "name": name,
        "code": code,
        "full": full,
        "train": [q for q in full if q["id"] not in held],
        "forms": forms,
        "held": held,
    }


TRACKS = {name: load_track(name) for name in ("Foundation", "Professional")}
ONTOLOGY = load_json(ROOT / "validation/architect/knowledge_ontology.json")


def ontology_tasks(code):
    out = {}
    for domain in ONTOLOGY["tracks"][code]["domains"].values():
        for task in domain["tasks"]:
            out[str(task["id"])] = task
    return out


ONTO_TASKS = {name: ontology_tasks(data["code"]) for name, data in TRACKS.items()}


def result(name, status, summary, findings=None, metrics=None):
    return {
        "validator": name,
        "status": status,
        "summary": summary,
        "findings": findings or [],
        "metrics": metrics or {},
    }


def v51_objective_training_floor():
    findings, metrics, status = [], {}, "PASS"
    floors = {"Foundation": 8, "Professional": 6}
    for name, data in TRACKS.items():
        counts = Counter(str(q.get("task_id")) for q in data["train"])
        floor = floors[name]
        low = sorted((task, n) for task, n in counts.items() if n < floor)
        if low:
            findings.append(
                f"{name}: {len(low)} objectives have fewer than {floor} ordinary training items: {low}."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "floor": floor,
            "minimum": min(counts.values()) if counts else 0,
            "median": statistics.median(counts.values()) if counts else 0,
            "below_floor": low,
        }
    return result(
        "51-objective-training-floor",
        status,
        "Prevents objectives from being represented more strongly in the exam route than in ordinary deliberate practice.",
        findings,
        metrics,
    )


def v52_heldout_training_pressure():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        tr = Counter(str(q.get("task_id")) for q in data["train"])
        ho = Counter(
            str(q.get("task_id"))
            for rows in data["forms"].values()
            for q in rows
        )
        over = []
        for task in sorted(set(tr) | set(ho)):
            train_n, held_n = tr[task], ho[task]
            ratio = held_n / max(1, train_n)
            if held_n > train_n:
                over.append((task, train_n, held_n, round(ratio, 3)))
        if over:
            findings.append(
                f"{name}: held-out exposure exceeds ordinary training for {len(over)} objectives: {over}."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "objectives": len(set(tr) | set(ho)),
            "heldout_exceeds_training": over,
            "policy": "held_out <= training per objective",
        }
    return result(
        "52-heldout-training-pressure",
        status,
        "Requires each objective to have at least as many ordinary training items as all held-out readiness items combined.",
        findings,
        metrics,
    )


def operator_families(q):
    text = q.get("question") or ""
    fam = {name for name, pat in OPERATOR_PATTERNS.items() if pat.search(text)}
    return fam or {"other"}


def v53_operator_practice_diversity():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["train"]:
            by_task[str(q.get("task_id"))].append(q)
        low = []
        detail = {}
        for task, rows in sorted(by_task.items()):
            fam = sorted(set().union(*(operator_families(q) for q in rows)))
            detail[task] = fam
            if len(fam) < 2:
                low.append((task, len(rows), fam))
        if low:
            findings.append(f"{name}: {len(low)} objectives train only one question-operator family: {low}.")
            status = "FAIL"
        metrics[name.lower()] = {
            "minimum_operator_families": 2,
            "low_diversity": low,
            "families_by_objective": detail,
        }
    return result(
        "53-operator-practice-diversity",
        status,
        "Requires every objective to be practiced through at least two question operators instead of one repeated exam phrasing.",
        findings,
        metrics,
    )


def v54_teaching_material_completeness():
    findings, metrics, status = [], {}, "PASS"
    for name, tasks in ONTO_TASKS.items():
        bad = []
        if name == "Foundation":
            for task_id, task in sorted(tasks.items()):
                units = task.get("score_report_units", [])
                if not units:
                    reasoning = task.get("reasoning", {})
                    fallback_ok = (
                        len(reasoning.get("primary_decision_rule_ids", [])) >= 1
                        and len(reasoning.get("primary_decision_hinges", [])) >= 1
                        and len(reasoning.get("primary_failure_modes", [])) >= 1
                        and len(task.get("sources", [])) >= 2
                        and task.get("questions", {}).get("training", 0) >= 6
                    )
                    if not fallback_ok:
                        bad.append((task_id, "missing-score-report-units-and-incomplete-reasoning-fallback"))
                    continue
                for unit in units:
                    lens = {
                        k: word_count(unit.get(k, ""))
                        for k in ("explanation", "example", "guidance")
                    }
                    if min(lens.values()) < 18:
                        bad.append((task_id, unit.get("id"), lens))
        else:
            for task_id, task in sorted(tasks.items()):
                lens = {
                    "explanation": word_count(task.get("explanation", "")),
                    "example": word_count(task.get("example", "")),
                    "guidance": word_count(task.get("guidance", "")),
                }
                if lens["explanation"] < 45 or lens["example"] < 18 or lens["guidance"] < 30:
                    bad.append((task_id, lens))
        if bad:
            findings.append(f"{name}: {len(bad)} teaching blocks are below the fixed completeness floor.")
            status = "FAIL"
        metrics[name.lower()] = {
            "bad_blocks": bad,
            "foundation_floor_words_each": 18 if name == "Foundation" else None,
            "professional_floors": (
                {"explanation": 45, "example": 18, "guidance": 30}
                if name == "Professional" else None
            ),
        }
    return result(
        "54-teaching-material-completeness",
        status,
        "Rejects objectives whose explanatory material is too thin to teach the decision before testing it.",
        findings,
        metrics,
    )


def v55_distractor_feedback_floor():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        bad = []
        total = 0
        for q in data["full"]:
            ks = keyset(q)
            for o in q.get("options", []):
                if o.get("letter") in ks:
                    continue
                total += 1
                wc = word_count(o.get("explanation", ""))
                if wc < 10:
                    bad.append((q["id"], o.get("letter"), wc))
        if bad:
            findings.append(f"{name}: {len(bad)}/{total} distractors have explanations shorter than 10 words.")
            status = "FAIL"
        metrics[name.lower()] = {
            "wrong_options": total,
            "short_feedback": bad,
            "minimum_words": 10,
        }
    return result(
        "55-distractor-feedback-floor",
        status,
        "Requires every wrong option to receive enough feedback to teach why the plausible alternative fails.",
        findings,
        metrics,
    )


def v56_keyed_rationale_grounding():
    findings, metrics, status = [], {}, "PASS"
    ceiling = 0.01
    for name, data in TRACKS.items():
        bad = []
        total = 0
        for q in data["full"]:
            st = tokset(stem(q))
            ks = keyset(q)
            for o in q.get("options", []):
                if o.get("letter") not in ks:
                    continue
                total += 1
                exp = o.get("explanation", "")
                if (
                    word_count(exp) < 25
                    and not RELATIONAL_RE.search(exp)
                    and not (st & tokset(exp))
                ):
                    bad.append((q["id"], o.get("letter"), word_count(exp)))
        rate = len(bad) / max(1, total)
        if rate > ceiling:
            findings.append(
                f"{name}: {len(bad)}/{total} ({rate:.2%}) keyed rationales are short and contain neither "
                f"a relational cue nor a scenario anchor; ceiling {ceiling:.0%}."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "keyed_options": total,
            "short_unanchored": bad,
            "rate": round(rate, 4),
            "ceiling": ceiling,
        }
    return result(
        "56-keyed-rationale-grounding",
        status,
        "Caps terse answer rationales that state a fact without tying it to the scenario or decision relation.",
        findings,
        metrics,
    )


def v57_feedback_parroting():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        bad = []
        for q in data["full"]:
            ks = keyset(q)
            for o in q.get("options", []):
                if o.get("letter") in ks:
                    continue
                exp = o.get("explanation", "")
                sim = cosine(o.get("text", ""), exp)
                if word_count(exp) < 28 and sim >= 0.82:
                    bad.append((q["id"], o.get("letter"), round(sim, 3), word_count(exp)))
        if bad:
            findings.append(
                f"{name}: {len(bad)} short distractor explanations mostly paraphrase the option instead of explaining the failure."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "parroting": bad,
            "definition": "wrong explanation <28 words and option/explanation cosine >=0.82",
        }
    return result(
        "57-feedback-parroting",
        status,
        "Rejects short distractor feedback that merely restates the wrong option.",
        findings,
        metrics,
    )


def primary_rules(name):
    c = Counter()
    for task in ONTO_TASKS[name].values():
        for rid in task.get("reasoning", {}).get("primary_decision_rule_ids", []):
            c[rid] += 1
    return c


def v58_foundation_professional_reasoning_bridge():
    findings, metrics, status = [], {}, "PASS"
    f = primary_rules("Foundation")
    p = primary_rules("Professional")
    professional_only_allowed = {"R15"}
    missing = sorted(
        rid for rid, n in p.items()
        if n and rid not in professional_only_allowed and f.get(rid, 0) == 0
    )
    if missing:
        findings.append(
            "Professional depends on primary reasoning rules never established as primary in Foundation: "
            + ", ".join(missing)
        )
        status = "FAIL"
    metrics = {
        "foundation_primary_rule_objectives": dict(sorted(f.items())),
        "professional_primary_rule_objectives": dict(sorted(p.items())),
        "professional_only_allowed": sorted(professional_only_allowed),
        "missing_bridge_rules": missing,
    }
    return result(
        "58-foundation-professional-reasoning-bridge",
        status,
        "Checks that Professional builds on reasoning patterns already established in Foundation, except explicitly Professional-only end-to-end reasoning.",
        findings,
        metrics,
    )


def v59_diverse_transfer_support():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["train"]:
            by_task[str(q.get("task_id"))].append(q)
        bad = []
        held_total = 0
        for rows in data["forms"].values():
            for q in rows:
                held_total += 1
                same = by_task[str(q.get("task_id"))]
                diverse = sum(cosine(stem(q), stem(x)) <= 0.45 for x in same)
                if diverse < 3:
                    bad.append((q["id"], str(q.get("task_id")), len(same), diverse))
        if bad:
            findings.append(
                f"{name}: {len(bad)}/{held_total} held-out items lack three lexically distinct same-objective training analogues."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "heldout_items": held_total,
            "insufficient_diverse_support": bad,
            "required_distinct_analogues": 3,
            "maximum_stem_cosine_for_distinct_analogue": 0.45,
        }
    return result(
        "59-diverse-transfer-support",
        status,
        "Requires unseen readiness decisions to be supported by multiple same-objective training analogues without relying on near-copy stems.",
        findings,
        metrics,
    )


def v60_objective_difficulty_cliffs():
    findings, metrics, status = [], {}, "PASS"
    limit = 2.5
    for name, data in TRACKS.items():
        tr = defaultdict(list)
        ho = defaultdict(list)
        for q in data["train"]:
            tr[str(q.get("task_id"))].append(structural_complexity(q))
        for rows in data["forms"].values():
            for q in rows:
                ho[str(q.get("task_id"))].append(structural_complexity(q))
        cliffs = []
        detail = []
        for task in sorted(tr):
            if not ho[task]:
                continue
            tmed = statistics.median(tr[task])
            hmed = statistics.median(ho[task])
            sd = max(statistics.pstdev(tr[task]) if len(tr[task]) > 1 else 0.0, 0.25)
            z = (hmed - tmed) / sd
            row = (task, len(tr[task]), len(ho[task]), round(tmed, 3), round(hmed, 3), round(z, 3))
            detail.append(row)
            if abs(z) > limit:
                cliffs.append(row)
        if cliffs:
            findings.append(
                f"{name}: {len(cliffs)} objectives have a held-out median more than {limit:.1f} training SD from the training median: {cliffs}."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "z_limit": limit,
            "cliffs": cliffs,
            "objective_difficulty": detail,
            "sd_floor": 0.25,
        }
    return result(
        "60-objective-difficulty-cliffs",
        status,
        "Detects extreme objective-level readiness cliffs while using a deliberately wide threshold to avoid treating small-sample noise as calibration evidence.",
        findings,
        metrics,
    )


VALIDATORS = [
    v51_objective_training_floor,
    v52_heldout_training_pressure,
    v53_operator_practice_diversity,
    v54_teaching_material_completeness,
    v55_distractor_feedback_floor,
    v56_keyed_rationale_grounding,
    v57_feedback_parroting,
    v58_foundation_professional_reasoning_bridge,
    v59_diverse_transfer_support,
    v60_objective_difficulty_cliffs,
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
        for f in r["findings"][:8]:
            print(f"      - {f}")
    summary = {
        "validators": len(results),
        "pass": sum(r["status"] == "PASS" for r in results),
        "warn": sum(r["status"] == "WARN" for r in results),
        "fail": sum(r["status"] == "FAIL" for r in results),
        "results": [{"validator": r["validator"], "status": r["status"]} for r in results],
    }
    (REPORT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"\nLearnability stress: {summary['pass']}/{summary['validators']} PASS, {summary['fail']} FAIL")
    return 1 if summary["fail"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

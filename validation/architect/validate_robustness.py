#!/usr/bin/env python3
"""Sixth Architect validator battery: robustness / calibration gates.

Validators 41-50 attack form-specific and objective-conditioned artifacts that can
survive ordinary corpus-level checks: answer-position priors within objectives,
multiple-response key-set priors, negative-stem ambiguity, epistemic-style cues,
conceptual sibling leakage across held-out forms, easy-tail concentration,
domain-specific difficulty drift, reasoning-rule/trap-family imbalance, and
semantically redundant multiple-response keys.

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
REPORT_DIR = ROOT / "validation" / "architect" / "robustness-reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

STOP = set("""
the a an and or to of in for is are was were be been with that this which what how
when where why who your their its from by as at on into than then so if can could
would should use using used team teams system systems application applications
claude agent agents architect architecture approach solution option choose select
best most appropriate following based needs need wants want must
""".split())

NEG_STEM_RE = re.compile(
    r"\b(which (?:is|are) not|which .* except|except for|least appropriate|least effective|"
    r"incorrect|false statement|does not|do not|cannot|should not|would not)\b",
    re.I,
)
NEG_TOKEN_RE = re.compile(r"\b(not|no|never|cannot|can't|without|except|least)\b", re.I)
DOUBLE_NEG_RE = re.compile(
    r"\b(not .* (?:without|unless|except)|cannot .* without|not .* impossible|"
    r"not .* fail|no .* without)\b",
    re.I,
)
HEDGE_RE = re.compile(
    r"\b(may|might|can|could|typically|usually|often|generally|sometimes|"
    r"where appropriate|when needed|depending on|if needed|as needed)\b",
    re.I,
)
ABS_RE = re.compile(
    r"\b(always|never|must|guarantee(?:d|s)?|only|entirely|completely|"
    r"regardless|impossible)\b",
    re.I,
)
COND_RE = re.compile(r"\b(if|when|unless|depending|provided that|as long as|where appropriate)\b", re.I)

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


def stem(q):
    return ((q.get("situation") or "") + " " + (q.get("question") or "")).strip()


def keyset(q):
    c = q.get("correct")
    return set(c if isinstance(c, list) else [c])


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
    forms = {f: [by_id[x] for x in meta["ids"] if x in by_id] for f, meta in ready["forms"].items()}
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


def js_divergence(a, b, keys):
    m = {k: (a.get(k, 0.0) + b.get(k, 0.0)) / 2 for k in keys}
    def kl(x):
        return sum(
            x.get(k, 0.0) * math.log(x.get(k, 0.0) / m[k], 2)
            for k in keys if x.get(k, 0.0) > 0 and m[k] > 0
        )
    return (kl(a) + kl(b)) / 2


def v41_objective_conditioned_key_position():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        rows = [q for q in data["train"] if isinstance(q.get("correct"), str) and len(q.get("options", [])) == 4]
        by_task = defaultdict(list)
        for q in rows:
            by_task[str(q.get("task_id"))].append(q)
        biased = []
        eligible = 0
        for task, qs in sorted(by_task.items()):
            if len(qs) < 8:
                continue
            eligible += 1
            c = Counter(q["correct"] for q in qs)
            top_letter, top_n = c.most_common(1)[0]
            share = top_n / len(qs)
            if share > 0.55:
                biased.append((task, len(qs), top_letter, round(share, 3), dict(c)))
        rate = len(biased) / max(1, eligible)
        if eligible >= 12 and rate > 0.12:
            findings.append(
                f"{name}: {len(biased)}/{eligible} eligible objectives ({rate:.1%}) have one answer letter "
                "above 55%, creating an objective-conditioned position prior."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "eligible_objectives": eligible,
            "biased_objectives": len(biased),
            "rate": round(rate, 4),
            "ceiling_rate": 0.12,
            "details": biased,
        }
    return result(
        "41-objective-conditioned-key-position",
        status,
        "Detects answer-letter priors that are invisible in global position balance but learnable within an objective.",
        findings,
        metrics,
    )


def v42_mr_keyset_prior_attack():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        priors = defaultdict(Counter)
        for q in data["train"]:
            if not isinstance(q.get("correct"), list):
                continue
            sig = (str(q.get("task_id")), len(q.get("options", [])), int(q.get("select") or len(q["correct"])))
            priors[sig][tuple(sorted(q["correct"]))] += 1

        hits = total = 0
        expected = []
        per_form = {}
        for form, rows in data["forms"].items():
            fh = ft = 0
            for q in rows:
                if not isinstance(q.get("correct"), list):
                    continue
                n = len(q.get("options", []))
                k = int(q.get("select") or len(q["correct"]))
                sig = (str(q.get("task_id")), n, k)
                if not priors[sig]:
                    continue
                pred = priors[sig].most_common(1)[0][0]
                gold = tuple(sorted(q["correct"]))
                fh += int(pred == gold)
                ft += 1
                expected.append(1 / math.comb(n, k))
            hits += fh
            total += ft
            per_form[form] = {"n": ft, "exact_accuracy": round(fh / max(1, ft), 4)}
        acc = hits / max(1, total)
        base = statistics.mean(expected) if expected else 0.0
        excess = acc - base
        if total >= 12 and excess > 0.12:
            findings.append(
                f"{name}: same-objective MR key-set prior predicts {acc:.1%} of {total} held-out MR keys "
                f"vs {base:.1%} random-combination baseline (+{excess:.1%}); ceiling +12 pp."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "heldout_mr_items": total,
            "exact_accuracy": round(acc, 4),
            "random_combination_baseline": round(base, 4),
            "excess": round(excess, 4),
            "ceiling_excess": 0.12,
            "per_form": per_form,
        }
    return result(
        "42-mr-keyset-prior-attack",
        status,
        "Tests whether multiple-response answer-letter combinations are predictable from same-objective training priors.",
        findings,
        metrics,
    )


def v43_negative_stem_integrity():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        neg_items = []
        double = []
        implicit = []
        for q in data["full"]:
            qtext = q.get("question") or ""
            is_neg = bool(NEG_STEM_RE.search(qtext))
            if is_neg:
                neg_items.append(q["id"])
                if DOUBLE_NEG_RE.search(qtext):
                    double.append(q["id"])
                # A negative stem should carry the polarity in the question,
                # not force the learner to infer it only from answer wording.
                if "?" not in qtext:
                    implicit.append(q["id"])
        share = len(neg_items) / max(1, len(data["full"]))
        if double:
            findings.append(f"{name}: {len(double)} questions contain high-risk double-negation patterns.")
            status = "FAIL"
        if share > 0.10:
            findings.append(f"{name}: negative/EXCEPT-style stems are {share:.1%} of the corpus; ceiling 10%.")
            status = "FAIL"
        metrics[name.lower()] = {
            "items": len(data["full"]),
            "negative_items": len(neg_items),
            "negative_share": round(share, 4),
            "ceiling_share": 0.10,
            "double_negation": double,
            "malformed_negative_stems": implicit,
            "sample": neg_items[:40],
        }
    return result(
        "43-negative-stem-integrity",
        status,
        "Rejects double-negation and excessive NOT/EXCEPT-style testing that rewards parsing traps over architecture judgment.",
        findings,
        metrics,
    )


def style_signature(text: str):
    return {
        "hedge": int(bool(HEDGE_RE.search(text or ""))),
        "absolute": int(bool(ABS_RE.search(text or ""))),
        "conditional": int(bool(COND_RE.search(text or ""))),
    }


def v44_epistemic_style_leakage():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        counts = {k: [0, 0] for k in ("hedge", "absolute", "conditional")}
        total_correct = total_wrong = 0
        for q in data["train"]:
            ks = keyset(q)
            for o in q.get("options", []):
                sig = style_signature(o.get("text") or "")
                correct = o["letter"] in ks
                if correct:
                    total_correct += 1
                else:
                    total_wrong += 1
                for k, val in sig.items():
                    if val:
                        counts[k][0 if correct else 1] += 1
        gaps = {}
        for k, (c, w) in counts.items():
            cr = c / max(1, total_correct)
            wr = w / max(1, total_wrong)
            gaps[k] = (cr, wr, cr - wr)
            if abs(cr - wr) > 0.09 and min(c, w) >= 12:
                findings.append(
                    f"{name}: {k} wording appears in {cr:.1%} of correct vs {wr:.1%} of wrong options "
                    f"(gap {cr-wr:+.1%}); ceiling |9 pp|."
                )
                status = "FAIL"
        metrics[name.lower()] = {
            "correct_options": total_correct,
            "wrong_options": total_wrong,
            "rates": {
                k: {"correct": round(v[0], 4), "wrong": round(v[1], 4), "gap": round(v[2], 4)}
                for k, v in gaps.items()
            },
            "ceiling_abs_gap": 0.09,
        }
    return result(
        "44-epistemic-style-leakage",
        status,
        "Checks whether hedging, absolutes, or conditional phrasing become a content-free signal for the correct answer.",
        findings,
        metrics,
    )


def v45_cross_form_conceptual_sibling_leakage():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        high = []
        pair_counts = Counter()
        forms = sorted(data["forms"])
        for fa, fb in itertools.combinations(forms, 2):
            for qa in data["forms"][fa]:
                for qb in data["forms"][fb]:
                    if str(qa.get("task_id")) != str(qb.get("task_id")):
                        continue
                    ss = cosine(stem(qa), stem(qb))
                    if ss < 0.52:
                        continue
                    # Also require answer-concept proximity for a high-confidence
                    # sibling that could make a later held-out form familiar.
                    ca = " ".join(o.get("text") or "" for o in qa.get("options", []) if o["letter"] in keyset(qa))
                    cb = " ".join(o.get("text") or "" for o in qb.get("options", []) if o["letter"] in keyset(qb))
                    cs = cosine(ca, cb)
                    if cs >= 0.34:
                        high.append((fa, qa["id"], fb, qb["id"], str(qa.get("task_id")), round(ss, 3), round(cs, 3)))
                        pair_counts[(fa, fb)] += 1
        total_pairs = sum(len(data["forms"][a]) * len(data["forms"][b]) for a, b in itertools.combinations(forms, 2))
        if len(high) > (6 if name == "Foundation" else 4):
            findings.append(
                f"{name}: {len(high)} high-confidence conceptual sibling pairs exist across held-out forms; "
                f"ceiling {6 if name == 'Foundation' else 4}."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "high_confidence_pairs": len(high),
            "ceiling": 6 if name == "Foundation" else 4,
            "pair_counts": {f"{a}-{b}": n for (a, b), n in pair_counts.items()},
            "pairs": high[:50],
            "candidate_cross_form_pairs": total_pairs,
            "definition": "same objective; stem cosine >=0.52; keyed-answer cosine >=0.34",
        }
    return result(
        "45-cross-form-conceptual-sibling-leakage",
        status,
        "Prevents one held-out form from teaching a near-sibling question that appears on a later held-out form.",
        findings,
        metrics,
    )


def percentile(values, p):
    vals = sorted(values)
    if not vals:
        return 0.0
    idx = (len(vals) - 1) * p
    lo, hi = math.floor(idx), math.ceil(idx)
    if lo == hi:
        return vals[lo]
    return vals[lo] * (hi - idx) + vals[hi] * (idx - lo)


def v46_easy_tail_concentration():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        train_scores = [structural_complexity(q) for q in data["train"]]
        q20 = percentile(train_scores, 0.20)
        forms = {}
        for form, rows in data["forms"].items():
            scores = [structural_complexity(q) for q in rows]
            easy = sum(s <= q20 for s in scores)
            share = easy / max(1, len(scores))
            forms[form] = {
                "items": len(scores),
                "easy_items": easy,
                "easy_share": round(share, 4),
                "median": round(statistics.median(scores), 4),
            }
            if share > 0.34:
                findings.append(
                    f"{name} readiness {form.upper()}: {share:.1%} of items fall in the easiest training quintile; ceiling 34%."
                )
                status = "FAIL"
        metrics[name.lower()] = {
            "training_q20": round(q20, 4),
            "forms": forms,
            "ceiling_easy_share": 0.34,
        }
    return result(
        "46-easy-tail-concentration",
        status,
        "Checks that no readiness form is padded with a disproportionate share of structurally easy training-level items.",
        findings,
        metrics,
    )


def v47_domain_difficulty_drift():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        form_stats = {}
        by_form_domain = defaultdict(lambda: defaultdict(list))
        for form, rows in data["forms"].items():
            for q in rows:
                by_form_domain[form][int(q.get("domain", 0))].append(structural_complexity(q))
        domains = sorted({d for x in by_form_domain.values() for d in x})
        drift = []
        for d in domains:
            vals = []
            for form in sorted(data["forms"]):
                xs = by_form_domain[form].get(d, [])
                if len(xs) >= 6:
                    vals.append((form, statistics.mean(xs), statistics.pstdev(xs) if len(xs) > 1 else 0.0, len(xs)))
            if len(vals) < 2:
                continue
            means = [x[1] for x in vals]
            pooled = math.sqrt(statistics.mean([x[2] ** 2 for x in vals])) or 0.25
            span_sd = (max(means) - min(means)) / pooled
            drift.append((d, round(span_sd, 3), [(f, round(m, 3), n) for f, m, _, n in vals]))
            if span_sd > 0.80:
                findings.append(f"{name} domain {d}: held-out mean-complexity span is {span_sd:.2f} pooled SD across forms; ceiling 0.80.")
                status = "FAIL"
        metrics[name.lower()] = {
            "evaluated_domains": len(drift),
            "ceiling_pooled_sd_span": 0.80,
            "domain_drift": drift,
        }
    return result(
        "47-domain-difficulty-drift",
        status,
        "Checks same-domain difficulty consistency across independent held-out forms instead of only whole-form averages.",
        findings,
        metrics,
    )


def reasoning_ids(task, field):
    reasoning = task.get("reasoning", {})
    vals = reasoning.get(field, [])
    out = []
    for v in vals:
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, dict) and v.get("id"):
            out.append(v["id"])
    return out


def v48_reasoning_rule_form_parity():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        task_meta = ONTO_TASKS[name]
        dist = {}
        union = set()
        for form, rows in data["forms"].items():
            c = Counter()
            for q in rows:
                task = task_meta.get(str(q.get("task_id")), {})
                ids = reasoning_ids(task, "primary_decision_rule_ids")
                for rid in ids:
                    c[rid] += 1 / max(1, len(ids))
            n = sum(c.values()) or 1
            dist[form] = {k: v / n for k, v in c.items()}
            union |= set(c)
        pairwise = []
        for a, b in itertools.combinations(sorted(dist), 2):
            js = js_divergence(dist[a], dist[b], union)
            pairwise.append((a, b, round(js, 4)))
            if js > 0.16:
                findings.append(f"{name}: readiness {a.upper()}/{b.upper()} decision-rule mix JS divergence {js:.3f}; ceiling 0.16.")
                status = "FAIL"
        missing = {f: sorted(union - set(d)) for f, d in dist.items()}
        for f, miss in missing.items():
            if len(miss) > 2:
                findings.append(f"{name} readiness {f.upper()}: misses {len(miss)} decision-rule families present in sibling forms.")
                status = "FAIL"
        metrics[name.lower()] = {
            "rule_families": sorted(union),
            "pairwise_js": pairwise,
            "ceiling_js": 0.16,
            "missing_by_form": missing,
        }
    return result(
        "48-reasoning-rule-form-parity",
        status,
        "Checks that held-out forms sample comparable reasoning-rule families rather than only comparable official objectives.",
        findings,
        metrics,
    )


def v49_trap_family_form_parity():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        task_meta = ONTO_TASKS[name]
        dist = {}
        union = set()
        for form, rows in data["forms"].items():
            c = Counter()
            for q in rows:
                task = task_meta.get(str(q.get("task_id")), {})
                ids = reasoning_ids(task, "primary_trap_family_ids")
                for rid in ids:
                    c[rid] += 1 / max(1, len(ids))
            n = sum(c.values()) or 1
            dist[form] = {k: v / n for k, v in c.items()}
            union |= set(c)
        pairwise = []
        for a, b in itertools.combinations(sorted(dist), 2):
            js = js_divergence(dist[a], dist[b], union)
            pairwise.append((a, b, round(js, 4)))
            if js > 0.18:
                findings.append(f"{name}: readiness {a.upper()}/{b.upper()} trap-family mix JS divergence {js:.3f}; ceiling 0.18.")
                status = "FAIL"
        missing = {f: sorted(union - set(d)) for f, d in dist.items()}
        for f, miss in missing.items():
            if len(miss) > 2:
                findings.append(f"{name} readiness {f.upper()}: misses {len(miss)} trap families present in sibling forms.")
                status = "FAIL"
        metrics[name.lower()] = {
            "trap_families": sorted(union),
            "pairwise_js": pairwise,
            "ceiling_js": 0.18,
            "missing_by_form": missing,
        }
    return result(
        "49-trap-family-form-parity",
        status,
        "Checks parity of plausible failure/trap families across held-out forms.",
        findings,
        metrics,
    )


def v50_mr_semantic_independence():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        redundant_keys = []
        collapsed_wrong = []
        total = 0
        for q in data["full"]:
            if not isinstance(q.get("correct"), list):
                continue
            total += 1
            ks = keyset(q)
            correct = [o for o in q.get("options", []) if o["letter"] in ks]
            wrong = [o for o in q.get("options", []) if o["letter"] not in ks]
            key_pairs = [
                (a["letter"], b["letter"], cosine(a.get("text") or "", b.get("text") or ""))
                for a, b in itertools.combinations(correct, 2)
            ]
            if key_pairs and max(x[2] for x in key_pairs) >= 0.72:
                redundant_keys.append((q["id"], [(a, b, round(s, 3)) for a, b, s in key_pairs if s >= 0.72]))
            wrong_pairs = [
                cosine(a.get("text") or "", b.get("text") or "")
                for a, b in itertools.combinations(wrong, 2)
            ]
            if len(wrong_pairs) >= 3 and statistics.median(wrong_pairs) >= 0.58:
                collapsed_wrong.append((q["id"], round(statistics.median(wrong_pairs), 3)))
        key_rate = len(redundant_keys) / max(1, total)
        wrong_rate = len(collapsed_wrong) / max(1, total)
        if key_rate > 0.06:
            findings.append(f"{name}: {key_rate:.1%} of MR items contain near-duplicate keyed answers; ceiling 6%.")
            status = "FAIL"
        if wrong_rate > 0.08:
            findings.append(f"{name}: {wrong_rate:.1%} of MR items have a semantically collapsed distractor set; ceiling 8%.")
            status = "FAIL"
        metrics[name.lower()] = {
            "mr_items": total,
            "redundant_key_items": len(redundant_keys),
            "redundant_key_rate": round(key_rate, 4),
            "collapsed_distractor_items": len(collapsed_wrong),
            "collapsed_distractor_rate": round(wrong_rate, 4),
            "ceilings": {"redundant_keys": 0.06, "collapsed_distractors": 0.08},
            "redundant_key_sample": redundant_keys[:30],
            "collapsed_distractor_sample": collapsed_wrong[:30],
        }
    return result(
        "50-mr-semantic-independence",
        status,
        "Rejects multiple-response items whose keyed answers are synonyms or whose distractors collapse into one repeated idea.",
        findings,
        metrics,
    )


VALIDATORS = [
    v41_objective_conditioned_key_position,
    v42_mr_keyset_prior_attack,
    v43_negative_stem_integrity,
    v44_epistemic_style_leakage,
    v45_cross_form_conceptual_sibling_leakage,
    v46_easy_tail_concentration,
    v47_domain_difficulty_drift,
    v48_reasoning_rule_form_parity,
    v49_trap_family_form_parity,
    v50_mr_semantic_independence,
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
    print(f"\nRobustness stress: {summary['pass']}/{summary['validators']} PASS, {summary['fail']} FAIL")
    return 1 if summary["fail"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

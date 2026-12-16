#!/usr/bin/env python3
"""Fourth Architect validator battery: semantic stress / metamorphic quality gates.

Validators 21-30 attack a different failure class from the core, judgment, and
red-team suites: whether the corpus teaches conditional architectural judgment,
or merely stable answer strategies that can be memorized per objective.

These are deterministic corpus-level heuristics. They are regression gates, not
claims of formal psychometric validation.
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
REPORT_DIR = ROOT / "validation" / "architect" / "stress-reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

STOP = set("""
the a an and or to of in for is are was were be been with that this which what how
when where why who your their its from by as at on into than then so if can could
would should use using used team teams system systems application applications
claude agent agents architect architecture approach solution option choose select
best most appropriate following based needs need wants want must
""".split())

STRATEGIES = {
    "dynamic_orchestration": re.compile(r"\b(orchestrat|dynamic(?:ally)?|worker tasks?|adaptive|agent team)\w*\b", re.I),
    "fixed_workflow": re.compile(r"\b(fixed|deterministic|prompt chain|prompt-chain|predefined|pipeline|known steps?)\w*\b", re.I),
    "parallel": re.compile(r"\b(parallel|concurrent|fan[- ]?out|independent)\w*\b", re.I),
    "sequential": re.compile(r"\b(sequence|sequential|ordered|one after|before .* after)\w*\b", re.I),
    "human_gate": re.compile(r"\b(human|approval|approve|manual review|escalat)\w*\b", re.I),
    "hard_enforcement": re.compile(r"\b(hook|permission|deny|authorization|allowlist|policy gate|pretooluse|mandatory gate)\w*\b", re.I),
    "prompt_guidance": re.compile(r"\b(prompt|instruction|claude\.md|guidance|tell the model)\w*\b", re.I),
    "least_privilege": re.compile(r"\b(least privilege|read-only|restricted tools?|narrow tools?|capabilit)\w*\b", re.I),
    "retrieval_grounding": re.compile(r"\b(retriev|ground|citation|source passage|knowledge base|search results?)\w*\b", re.I),
    "cache": re.compile(r"\b(cache|caching|cached|prefix reuse)\w*\b", re.I),
    "batch": re.compile(r"\b(batch|asynchronous batch)\w*\b", re.I),
    "stronger_model": re.compile(r"\b(stronger|more capable|largest model|strongest|higher[- ]tier|opus)\w*\b", re.I),
    "cheaper_faster_model": re.compile(r"\b(fast tier|cheaper|lower[- ]cost|smaller model|balanced tier|low-cost)\w*\b", re.I),
    "evaluation": re.compile(r"\b(eval|evaluation|measure|metric|accuracy|test set|validation set|benchmark)\w*\b", re.I),
    "retry": re.compile(r"\b(retry|backoff|retryable|transient)\w*\b", re.I),
    "escalation": re.compile(r"\b(escalat|handoff|human review)\w*\b", re.I),
    "structured_output": re.compile(r"\b(structured|schema|json|typed|machine-readable)\w*\b", re.I),
    "mcp": re.compile(r"\b(mcp|model context protocol)\w*\b", re.I),
    "subagent": re.compile(r"\b(subagent|sub-agent|agentdefinition|delegate)\w*\b", re.I),
    "direct_execution": re.compile(r"\b(direct execution|execute directly|apply directly|editing mode)\w*\b", re.I),
    "plan_mode": re.compile(r"\b(plan mode|planning mode|plan first)\w*\b", re.I),
    "provenance": re.compile(r"\b(provenance|trace|source|evidence|audit trail)\w*\b", re.I),
    "sandbox": re.compile(r"\b(sandbox|isolat(?:ed|ion)|container)\w*\b", re.I),
    "checkpoint": re.compile(r"\b(checkpoint|resume|known-good|preserve state)\w*\b", re.I),
    "tool_search": re.compile(r"\b(tool search|bm25|regex tool)\w*\b", re.I),
}

OPERATOR_PATTERNS = [
    ("root_diagnosis", re.compile(r"\b(root cause|why|most likely|explains?|underlying issue|diagnos|check first)\b", re.I)),
    ("sequence", re.compile(r"\b(first|next|before|after|ordering|sequence|step)\b", re.I)),
    ("minimum_change", re.compile(r"\b(minimum|smallest|least change|most direct fix|direct fix)\b", re.I)),
    ("guarantee_control", re.compile(r"\b(guarantee|deterministic|enforce|prevent|block|hard requirement)\b", re.I)),
    ("tradeoff_selection", re.compile(r"\b(best|most appropriate|best fits|which .* use|which .* choose|which .* design|which .* approach|most effective)\b", re.I)),
    ("behavior_prediction", re.compile(r"\b(what happens|what should .* expect|how will|will .* still|outcome|receive as .* result)\b", re.I)),
    ("justification", re.compile(r"\b(why|justification|principle|reason)\b", re.I)),
]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def toks(text: str):
    return [
        x for x in re.findall(r"[a-z0-9][a-z0-9_-]*", (text or "").lower())
        if len(x) > 2 and x not in STOP
    ]


def jac(a, b):
    a, b = set(a), set(b)
    return len(a & b) / max(1, len(a | b))


def cosine_tokens(a, b):
    ca, cb = Counter(toks(a)), Counter(toks(b))
    keys = set(ca) | set(cb)
    den = (sum(v*v for v in ca.values()) ** 0.5) * (sum(v*v for v in cb.values()) ** 0.5)
    return sum(ca[k] * cb[k] for k in keys) / den if den else 0.0


def keyset(q):
    c = q.get("correct")
    return set(c if isinstance(c, list) else [c])


def stem(q):
    return ((q.get("situation") or "") + " " + (q.get("question") or "")).strip()


def strategies(text: str):
    return {name for name, pat in STRATEGIES.items() if pat.search(text or "")}


def option_signature(q, only_correct=True):
    ks = keyset(q)
    out = set()
    for o in q.get("options", []):
        if (o.get("letter") in ks) == only_correct:
            out |= strategies(o.get("text") or "")
    return out


def operator(q):
    text = q.get("question") or ""
    for name, pat in OPERATOR_PATTERNS:
        if pat.search(text):
            return name
    if isinstance(q.get("correct"), list):
        return "multi_select"
    return "plain_selection"


def load_track(name: str):
    if name == "Foundation":
        full = load_json(ROOT / "ccaf/data/imported_en.json") + load_json(ROOT / "ccaf/data/multi_en.json")
        ready = load_json(ROOT / "ccaf/data/readiness_ids.json")
        ontology_code = "CCAR-F"
    else:
        full = load_json(ROOT / "ccap/data/questions.json")
        ready = load_json(ROOT / "ccap/data/readiness_ids.json")
        ontology_code = "CCAR-P"
    by_id = {q["id"]: q for q in full}
    forms = {f: [by_id[x] for x in meta["ids"] if x in by_id] for f, meta in ready["forms"].items()}
    held = {q["id"] for rows in forms.values() for q in rows}
    return {
        "name": name,
        "ontology_code": ontology_code,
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
            out[task["id"]] = task
    return out


ONTO_TASKS = {k: ontology_tasks(v["ontology_code"]) for k, v in TRACKS.items()}


def result(name, status, summary, findings=None, metrics=None):
    return {
        "validator": name,
        "status": status,
        "summary": summary,
        "findings": findings or [],
        "metrics": metrics or {},
    }


def complexity(q):
    sit = toks(q.get("situation") or "")
    fam = len(strategies(q.get("situation") or ""))
    op = operator(q) != "plain_selection"
    mr = isinstance(q.get("correct"), list)
    return 0.03 * min(len(sit), 60) + 0.30 * min(fam, 4) + 0.25 * op + 0.45 * mr


def v21_strategy_prior_attack():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        # Attack A: global strategy priors learned across the whole training bank.
        counts = defaultdict(lambda: [1.0, 3.0])
        # Attack B: same-objective priors, which directly tests "for task X,
        # strategy Y is usually the answer" memorization.
        task_counts = defaultdict(lambda: defaultdict(lambda: [1.0, 3.0]))
        for q in data["train"]:
            if isinstance(q.get("correct"), list):
                continue
            ks = keyset(q)
            task = str(q.get("task_id"))
            for o in q["options"]:
                sig = strategies(o["text"])
                for strategy in sig:
                    bucket = 0 if o["letter"] in ks else 1
                    counts[strategy][bucket] += 1
                    task_counts[task][strategy][bucket] += 1

        global_logodds = {
            strategy: math.log((c / (c + w)) / 0.25)
            for strategy, (c, w) in counts.items()
        }

        def run_attack(per_task=False):
            hit = total = 0
            per_form = {}
            for form, rows in data["forms"].items():
                fh = ft = 0
                for q in rows:
                    if isinstance(q.get("correct"), list):
                        continue
                    if per_task:
                        task = str(q.get("task_id"))
                        lod = {
                            strategy: math.log((c / (c + w)) / 0.25)
                            for strategy, (c, w) in task_counts[task].items()
                        }
                    else:
                        lod = global_logodds
                    scored = []
                    for o in q["options"]:
                        score = sum(lod.get(strategy, 0.0) for strategy in strategies(o["text"]))
                        scored.append((score, o["letter"]))
                    if len({round(x[0], 9) for x in scored}) == 1:
                        continue
                    pred = max(scored)[1]
                    fh += int(pred in keyset(q))
                    ft += 1
                hit += fh
                total += ft
                per_form[form] = {"n": ft, "accuracy": round(fh / max(1, ft), 4)}
            acc = hit / max(1, total)
            return {
                "informative_items": total,
                "accuracy": round(acc, 4),
                "chance": 0.25,
                "excess": round(acc - 0.25, 4),
                "per_form": per_form,
            }

        global_attack = run_attack(False)
        same_task_attack = run_attack(True)
        for label, attack in (("global", global_attack), ("same-objective", same_task_attack)):
            if attack["informative_items"] >= 40 and attack["excess"] > 0.10:
                findings.append(
                    f"{name}: {label} strategy-prior attacker scores "
                    f"{attack['accuracy']:.1%} on {attack['informative_items']} informative held-out singles "
                    f"vs 25% chance (+{attack['excess']:.1%})."
                )
                status = "FAIL"

        metrics[name.lower()] = {
            "global_attack": global_attack,
            "same_objective_attack": same_task_attack,
            "top_global_strategy_priors": sorted(
                ((strategy, round(value, 3), counts[strategy]) for strategy, value in global_logodds.items()),
                key=lambda x: -abs(x[1])
            )[:15],
        }
    return result("21-strategy-prior-key-attack", status,
                  "Attempts to answer unseen questions from global and same-objective architecture-strategy priors while ignoring the scenario.",
                  findings, metrics)


def v22_mr_combination_attack():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        train_mr = [q for q in data["train"] if isinstance(q.get("correct"), list)]
        corr = Counter()
        seen = Counter()
        for q in train_mr:
            ks = keyset(q)
            for o in q["options"]:
                for s in strategies(o["text"]):
                    seen[s] += 1
                    if o["letter"] in ks:
                        corr[s] += 1
        probs = {s: (corr[s] + 1) / (seen[s] + 2) for s in seen}
        element_hits = element_total = exact_hits = exact_total = 0
        baseline_elements = []
        baseline_exact = []
        per_form = {}
        for form, rows in data["forms"].items():
            f_exact = f_total = 0
            for q in rows:
                if not isinstance(q.get("correct"), list):
                    continue
                k = q.get("select") or len(q["correct"])
                scored = []
                informative = False
                for o in q["options"]:
                    ps = [probs.get(s, 0.5) for s in strategies(o["text"])]
                    score = statistics.mean(ps) if ps else 0.5
                    informative |= bool(ps)
                    scored.append((score, o["letter"]))
                if not informative:
                    continue
                pred = {x[1] for x in sorted(scored, reverse=True)[:k]}
                gold = keyset(q)
                element_hits += len(pred & gold)
                element_total += k
                exact_hits += int(pred == gold)
                exact_total += 1
                f_exact += int(pred == gold)
                f_total += 1
                n = len(q["options"])
                baseline_elements.append(k / n)
                baseline_exact.append(1 / math.comb(n, k))
            per_form[form] = {"n": f_total, "exact_accuracy": round(f_exact / max(1, f_total), 4)}
        elem_acc = element_hits / max(1, element_total)
        elem_base = statistics.mean(baseline_elements) if baseline_elements else 0
        exact_acc = exact_hits / max(1, exact_total)
        exact_base = statistics.mean(baseline_exact) if baseline_exact else 0
        if exact_total >= 8 and elem_acc - elem_base > 0.14:
            findings.append(f"{name}: MR strategy-prior attack selects {elem_acc:.1%} of keyed elements vs {elem_base:.1%} random baseline (+{elem_acc-elem_base:.1%}).")
            status = "FAIL"
        if exact_total >= 8 and exact_acc > max(0.30, exact_base * 2.5):
            findings.append(f"{name}: MR exact-set attack reaches {exact_acc:.1%} vs {exact_base:.1%} random-set baseline.")
            status = "FAIL"
        metrics[name.lower()] = {
            "informative_mr_items": exact_total,
            "element_accuracy": round(elem_acc, 4),
            "element_random_baseline": round(elem_base, 4),
            "exact_accuracy": round(exact_acc, 4),
            "exact_random_baseline": round(exact_base, 4),
            "per_form": per_form,
        }
    return result("22-mr-combination-attack", status,
                  "Tests whether multiple-response keys can be reconstructed from answer-strategy priors without scenario reasoning.", findings, metrics)


def v23_objective_key_strategy_concentration():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["train"]:
            if not isinstance(q.get("correct"), list):
                by_task[str(q.get("task_id"))].append(q)
        weak = []
        exempted = []
        eligible = 0
        task_meta = ONTO_TASKS[name]
        for task, rows in sorted(by_task.items()):
            if len(rows) < 6:
                continue
            sigs = [tuple(sorted(option_signature(q))) for q in rows]
            classified = [s for s in sigs if s]
            if len(classified) < 4:
                continue
            eligible += 1
            top_sig, top_n = Counter(classified).most_common(1)[0]
            share = top_n / len(classified)
            subject = strategies(task_meta.get(task, {}).get("statement", ""))
            # If the official objective explicitly names the mechanism, repeated
            # use of that mechanism is scope coverage, not a memorization defect.
            if top_sig and set(top_sig).issubset(subject):
                exempted.append((task, top_sig, round(share, 3), sorted(subject)))
                continue
            if share > 0.55:
                weak.append((task, len(rows), len(classified), top_sig, round(share, 3)))
        non_exempt_eligible = max(0, eligible - len(exempted))
        rate = len(weak) / max(1, non_exempt_eligible)
        if rate > 0.15:
            findings.append(f"{name}: {len(weak)}/{non_exempt_eligible} non-mechanism-specific objectives are dominated (>55%) by one correct strategy signature.")
            status = "FAIL"
        metrics[name.lower()] = {
            "eligible_objectives": eligible,
            "mechanism_specific_exemptions": exempted,
            "non_exempt_eligible": non_exempt_eligible,
            "concentrated_objectives": len(weak),
            "rate": round(rate, 4),
            "details": weak,
        }
    return result("23-objective-key-strategy-concentration", status,
                  "Detects unintended one-strategy objectives while exempting official tasks explicitly scoped to that mechanism.", findings, metrics)


def v24_objective_operator_diversity():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["train"]:
            by_task[str(q.get("task_id"))].append(q)
        weak = []
        eligible = 0
        for task, rows in sorted(by_task.items()):
            if len(rows) < 6:
                continue
            eligible += 1
            ops = Counter(operator(q) for q in rows)
            top_share = max(ops.values()) / len(rows)
            if len(ops) < 2 or top_share > 0.75:
                weak.append((task, len(rows), dict(ops), round(top_share, 3)))
        rate = len(weak) / max(1, eligible)
        if rate > 0.12:
            findings.append(f"{name}: {len(weak)}/{eligible} objectives with >=6 training items are dominated by one question operator (>75%) or have no operator diversity.")
            status = "FAIL"
        metrics[name.lower()] = {
            "eligible_objectives": eligible,
            "weak_objectives": len(weak),
            "rate": round(rate, 4),
            "details": weak,
        }
    return result("24-objective-operator-diversity", status,
                  "Requires objective practice to vary the reasoning operator rather than repeating one question grammar.", findings, metrics)


def v25_boundary_contrast_coverage():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["train"]:
            if isinstance(q.get("correct"), str) and option_signature(q):
                by_task[str(q.get("task_id"))].append(q)
        covered, eligible = [], []
        examples = []
        for task, rows in sorted(by_task.items()):
            if len(rows) < 6:
                continue
            eligible.append(task)
            found = None
            for a, b in itertools.combinations(rows, 2):
                ss = cosine_tokens(a.get("situation") or "", b.get("situation") or "")
                if ss < 0.20:
                    continue
                sa, sb = option_signature(a), option_signature(b)
                if sa and sb and sa != sb:
                    found = (a["id"], b["id"], round(ss, 3), sorted(sa), sorted(sb))
                    break
            if found:
                covered.append(task)
                if len(examples) < 12:
                    examples.append((task,) + found)
        rate = len(covered) / max(1, len(eligible))
        if len(eligible) >= 10 and rate < 0.55:
            findings.append(f"{name}: only {len(covered)}/{len(eligible)} eligible objectives ({rate:.1%}) contain a semantically near-neighbor boundary pair where the correct strategy changes; floor 55%.")
            status = "FAIL"
        metrics[name.lower()] = {
            "similarity": "cosine bag-of-content-tokens >= 0.20",
            "eligible_objectives": len(eligible),
            "covered_objectives": len(covered),
            "coverage": round(rate, 4),
            "covered_examples": examples,
            "missing_objectives": [x for x in eligible if x not in set(covered)],
        }
    return result("25-boundary-contrast-coverage", status,
                  "Looks for semantically near-neighbor scenarios where the correct strategy flips because the architectural hinge changes.", findings, metrics)


def v26_cross_key_contradiction():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["full"]:
            if isinstance(q.get("correct"), str):
                by_task[str(q.get("task_id"))].append(q)
        clashes = []
        for task, rows in by_task.items():
            option_rows = []
            for q in rows:
                ks = keyset(q)
                for o in q["options"]:
                    option_rows.append((q, o, o["letter"] in ks, set(toks(o["text"]))))
            for (qa, oa, ca, ta), (qb, ob, cb, tb) in itertools.combinations(option_rows, 2):
                if qa["id"] == qb["id"] or ca == cb:
                    continue
                os = jac(ta, tb)
                if os < 0.82:
                    continue
                ss = jac(toks(stem(qa)), toks(stem(qb)))
                if ss >= 0.42:
                    clashes.append((task, qa["id"], oa["letter"], qb["id"], ob["letter"], round(os, 3), round(ss, 3)))
        if clashes:
            findings.append(f"{name}: {len(clashes)} highly similar option statements flip correctness inside a similar same-objective context.")
            status = "FAIL"
        metrics[name.lower()] = {"high_confidence_clashes": clashes[:30], "count": len(clashes)}
    return result("26-cross-key-contradiction", status,
                  "Flags near-identical answer statements that switch truth value across similar scenarios in the same objective.", findings, metrics)


def v27_explanation_option_alignment():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        bad = []
        total = 0
        for q in data["full"]:
            opts = q.get("options", [])
            for o in opts:
                exp = o.get("explanation") or ""
                if len(toks(exp)) < 8:
                    continue
                total += 1
                own = jac(toks(o.get("text") or ""), toks(exp))
                others = [
                    jac(toks(x.get("text") or ""), toks(exp))
                    for x in opts if x["letter"] != o["letter"]
                ]
                other = max(others, default=0)
                if own < 0.035 and other >= own + 0.12:
                    bad.append((q["id"], o["letter"], round(own, 3), round(other, 3)))
        rate = len(bad) / max(1, total)
        if rate > 0.045:
            findings.append(f"{name}: {len(bad)}/{total} option explanations ({rate:.1%}) are weakly anchored to their own option but strongly anchored to another option; ceiling 4.5%.")
            status = "FAIL"
        metrics[name.lower()] = {
            "evaluated_explanations": total,
            "misaligned_count": len(bad),
            "rate": round(rate, 4),
            "sample": bad[:40],
        }
    return result("27-explanation-option-alignment", status,
                  "Checks that feedback explains the option actually selected instead of drifting into a generic answer-key explanation.", findings, metrics)


def v28_cross_form_objective_calibration():
    findings, metrics, status = [], {}, "PASS"

    def js_divergence(p, q, keys):
        m = {k: (p.get(k, 0.0) + q.get(k, 0.0)) / 2 for k in keys}
        def kl(a):
            return sum(
                a.get(k, 0.0) * math.log(a.get(k, 0.0) / m[k], 2)
                for k in keys if a.get(k, 0.0) > 0 and m[k] > 0
            )
        return (kl(p) + kl(q)) / 2

    for name, data in TRACKS.items():
        dist = {}
        missing = {}
        all_tasks = set(ONTO_TASKS[name])
        for form, rows in data["forms"].items():
            c = Counter(str(q.get("task_id")) for q in rows)
            n = sum(c.values())
            dist[form] = {k: v / n for k, v in c.items()}
            missing[form] = sorted(all_tasks - set(c))
        keys = sorted(all_tasks)
        pair_metrics = []
        for a, b in itertools.combinations(sorted(dist), 2):
            js = js_divergence(dist[a], dist[b], keys)
            tv = sum(abs(dist[a].get(k,0)-dist[b].get(k,0)) for k in keys) / 2
            pair_metrics.append((a, b, round(js, 4), round(tv, 4)))
            if js > 0.15 or tv > 0.40:
                findings.append(f"{name}: readiness forms {a.upper()}/{b.upper()} have excessive objective-mix drift (JS={js:.3f}, total-variation={tv:.3f}).")
                status = "FAIL"
        for form, miss in missing.items():
            if miss:
                findings.append(f"{name}: readiness {form.upper()} omits {len(miss)} official objectives.")
                status = "FAIL"
        metrics[name.lower()] = {
            "pairwise_form_mix": pair_metrics,
            "ceilings": {"jensen_shannon": 0.15, "total_variation": 0.40},
            "missing_objectives": missing,
        }
    return result("28-cross-form-objective-calibration", status,
                  "Checks whole-form objective-mix parity so one held-out form cannot overemphasize a narrow subset of tasks.", findings, metrics)


def v29_ontology_literal_match_shortcut():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        task_meta = ONTO_TASKS[name]
        hits = total = 0
        examples = []
        for q in data["train"]:
            if not isinstance(q.get("correct"), str):
                continue
            task = task_meta.get(str(q.get("task_id")))
            if not task:
                continue
            reasoning = task.get("reasoning", {})
            rule_text = " ".join(
                (r.get("name", "") + " " + r.get("rule", "") + " " + r.get("decision_hinge", ""))
                for r in reasoning.get("primary_decision_rules", [])
            )
            rt = set(toks(rule_text))
            if len(rt) < 5:
                continue
            scores = {o["letter"]: jac(rt, toks(o["text"])) for o in q["options"]}
            c = q["correct"]
            if scores[c] == max(scores.values()) and list(scores.values()).count(scores[c]) == 1:
                hits += 1
                if len(examples) < 20:
                    examples.append((q["id"], str(q.get("task_id")), round(scores[c], 3), {k: round(v,3) for k,v in scores.items()}))
            total += 1
        rate = hits / max(1, total)
        if total >= 100 and rate > 0.43:
            findings.append(f"{name}: the correct option is the unique closest lexical match to the objective's primary Decision Map rule in {rate:.1%} of training singles (>43%).")
            status = "FAIL"
        metrics[name.lower()] = {
            "items": total,
            "unique_rule_match_hits": hits,
            "rate": round(rate, 4),
            "examples": examples,
        }
    return result("29-ontology-literal-match-shortcut", status,
                  "Attacks rote Decision-Map matching: applying the rule should matter more than copying its vocabulary.", findings, metrics)


def v30_strategy_reversal_coverage():
    findings, metrics, status = [], {}, "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["train"]:
            if isinstance(q.get("correct"), str):
                by_task[str(q.get("task_id"))].append(q)
        eligible = []
        covered = []
        details = {}
        for task, rows in sorted(by_task.items()):
            if len(rows) < 6:
                continue
            strategy_correct = defaultdict(int)
            strategy_wrong = defaultdict(int)
            classified_q = 0
            for q in rows:
                has_any = False
                ks = keyset(q)
                for o in q["options"]:
                    sig = strategies(o["text"])
                    if sig:
                        has_any = True
                    for s in sig:
                        if o["letter"] in ks:
                            strategy_correct[s] += 1
                        else:
                            strategy_wrong[s] += 1
                classified_q += int(has_any)
            if classified_q < 4:
                continue
            eligible.append(task)
            reversals = sorted(
                s for s in strategy_correct
                if strategy_correct[s] >= 1 and strategy_wrong[s] >= 2
            )
            if reversals:
                covered.append(task)
            details[task] = {
                "items": len(rows),
                "classified_questions": classified_q,
                "reversible_strategies": reversals,
            }
        rate = len(covered) / max(1, len(eligible))
        if len(eligible) >= 10 and rate < 0.70:
            findings.append(f"{name}: only {len(covered)}/{len(eligible)} eligible objectives ({rate:.1%}) make at least one architecture strategy correct in one case and wrong in another; floor 70%.")
            status = "FAIL"
        metrics[name.lower()] = {
            "eligible_objectives": len(eligible),
            "covered_objectives": len(covered),
            "coverage": round(rate, 4),
            "missing_objectives": [x for x in eligible if x not in set(covered)],
            "details": details,
        }
    return result("30-strategy-reversal-coverage", status,
                  "Requires objectives to teach conditional strategy use: a technique should be correct under some hinges and wrong under others.", findings, metrics)


VALIDATORS = [
    v21_strategy_prior_attack,
    v22_mr_combination_attack,
    v23_objective_key_strategy_concentration,
    v24_objective_operator_diversity,
    v25_boundary_contrast_coverage,
    v26_cross_key_contradiction,
    v27_explanation_option_alignment,
    v28_cross_form_objective_calibration,
    v29_ontology_literal_match_shortcut,
    v30_strategy_reversal_coverage,
]


def write_report(r):
    stem_name = r["validator"]
    (REPORT_DIR / f"{stem_name}.json").write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")
    lines = [f"# {stem_name}", "", f"Status: **{r['status']}**", "", r["summary"], ""]
    if r["findings"]:
        lines += ["## Findings", ""] + [f"- {x}" for x in r["findings"]] + [""]
    lines += ["## Metrics", "", "~~~json", json.dumps(r["metrics"], indent=2), "~~~", ""]
    (REPORT_DIR / f"{stem_name}.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    results = []
    for fn in VALIDATORS:
        r = fn()
        results.append(r)
        write_report(r)
        print(f"{r['status']:<5} {r['validator']}: {r['summary']}")
        for f in r["findings"][:5]:
            print(f"      - {f}")
    summary = {
        "validators": len(results),
        "pass": sum(r["status"] == "PASS" for r in results),
        "warn": sum(r["status"] == "WARN" for r in results),
        "fail": sum(r["status"] == "FAIL" for r in results),
        "results": [{"validator": r["validator"], "status": r["status"]} for r in results],
    }
    (REPORT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"\nSemantic stress: {summary['pass']}/{summary['validators']} PASS, {summary['fail']} FAIL")
    return 1 if summary["fail"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Adversarial red-team validators for the Architect certification trainer.

These ten lenses intentionally do not re-check the normal blueprint/format gates.
They attack whether a learner could pass by exploiting corpus artifacts, whether
held-out forms are genuinely independent, and whether nominal coverage hides
low-diversity practice.

Heuristics are conservative regression gates, not psychometric validity claims.
"""
from __future__ import annotations

import json
import re
import statistics
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
REPORT_DIR = ROOT / "validation" / "architect" / "redteam-reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

STOP = set("""
the a an and or to of in for is are was were be been with that this which what how
when where why who your their its from by as at on into than then so if can could
would should use using used team teams system systems application applications
claude agent agents architect architecture approach solution option choose select
best most appropriate following based needs need wants want must
""".split())

DECISION_RE = re.compile(
    r"\b(best|most appropriate|most effective|should|next|first|root cause|"
    r"minimum|before|after|approach|strategy|design|choose|select|decision|"
    r"trade-?off|priority|sequence|architecture|redesign|recommend)\b", re.I
)

FAMILY_PATTERNS = {
    "cost_scale": re.compile(r"\b(cost|budget|price|token|volume|scale|throughput|batch|latency|sla)\w*\b", re.I),
    "security": re.compile(r"\b(secur|permission|least privilege|auth|compliance|audit|regulat|tenant|isola)\w*\b", re.I),
    "state_context": re.compile(r"\b(context|state|session|memory|cache|history|resume|persist|durable)\w*\b", re.I),
    "uncertainty": re.compile(r"\b(unknown|dynamic|ambiguous|uncertain|vary|varies|changing|discover|emerg|conflict)\w*\b", re.I),
    "quality_evidence": re.compile(r"\b(quality|accuracy|eval|evidence|source|provenance|ground|citation|trace|measure)\w*\b", re.I),
    "human_risk": re.compile(r"\b(human|approval|review|irrevers|destructive|risk|safety|external|side effect)\w*\b", re.I),
    "ordering": re.compile(r"\b(first|next|before|after|while|until|then|stage|step|sequence)\w*\b", re.I),
    "dependency": re.compile(r"\b(independent|dependent|parallel|fan-?out|orchestrat|worker|collaborat|handoff|coordinate)\w*\b", re.I),
    "reliability": re.compile(r"\b(reliab|availability|retry|failure|recover|timeout|idempot|fallback|monitor|observ)\w*\b", re.I),
    "scope_compatibility": re.compile(r"\b(both|all|shared|common|cross-|legacy|newer|existing|private|public|same|different|fixed|single|multiple|only|strictly|must|cannot|without)\w*\b", re.I),
    "data_contract": re.compile(r"\b(schema|structured|json|field|format|type|normaliz|output|input|contract|free-form|exact)\w*\b", re.I),
}

ABS_RE = re.compile(r"\b(always|never|guarantee(?:d|s)?|impossible|entirely|completely|regardless)\b", re.I)
NEG_RE = re.compile(r"\b(not|no|never|without|cannot|can't|doesn't|don't|instead)\b", re.I)
CAUSAL_RE = re.compile(r"\b(because|since|therefore|so that|whereas|while|instead|which|avoids?|prevents?|preserves?|reduces?)\b", re.I)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def tokens(text: str):
    return [
        t for t in re.findall(r"[a-z0-9][a-z0-9_-]*", (text or "").lower())
        if len(t) > 2 and t not in STOP
    ]


def stem(q):
    return " ".join([(q.get("situation") or "").strip(), (q.get("question") or "").strip()]).strip()


def keyset(q):
    c = q.get("correct")
    return set(c if isinstance(c, list) else [c])


def split_track(track: str):
    if track == "Foundation":
        full = load_json(ROOT / "ccaf" / "data" / "imported_en.json") + load_json(ROOT / "ccaf" / "data" / "multi_en.json")
        ready = load_json(ROOT / "ccaf" / "data" / "readiness_ids.json")
    else:
        full = load_json(ROOT / "ccap" / "data" / "questions.json")
        ready = load_json(ROOT / "ccap" / "data" / "readiness_ids.json")
    by_id = {q["id"]: q for q in full}
    forms = {
        name: [by_id[qid] for qid in meta.get("ids", []) if qid in by_id]
        for name, meta in ready.get("forms", {}).items()
    }
    held = {q["id"] for rows in forms.values() for q in rows}
    train = [q for q in full if q["id"] not in held]
    return {"full": full, "train": train, "forms": forms, "held": held}


TRACKS = {name: split_track(name) for name in ("Foundation", "Professional")}


def result(name, status, summary, findings=None, metrics=None):
    return {
        "validator": name,
        "status": status,
        "summary": summary,
        "findings": findings or [],
        "metrics": metrics or {},
    }


def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / max(1, len(a | b))


def shingles(text, n=5):
    ts = tokens(text)
    return {tuple(ts[i:i+n]) for i in range(max(0, len(ts)-n+1))}


def constraint_families(q):
    s = q.get("situation") or ""
    return {name for name, pat in FAMILY_PATTERNS.items() if pat.search(s)}


def item_complexity(q):
    fam = len(constraint_families(q))
    sit_len = len(tokens(q.get("situation") or ""))
    op = 1 if DECISION_RE.search(q.get("question") or "") else 0
    multi = 1 if isinstance(q.get("correct"), list) else 0
    opts = [set(tokens(o.get("text") or "")) for o in q.get("options", [])]
    pair = []
    for i in range(len(opts)):
        for j in range(i+1, len(opts)):
            pair.append(jaccard(opts[i], opts[j]))
    similarity = statistics.mean(pair) if pair else 0
    return 0.55 * min(fam, 4) + 0.25 * min(sit_len / 25.0, 2.0) + 0.35 * op + 0.45 * multi + 0.8 * similarity


def v11_semantic_heldout_leakage():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        train_by_task = defaultdict(list)
        for q in data["train"]:
            train_by_task[str(q.get("task_id"))].append(q)
        severe, suspicious, exact = [], [], []
        for form, rows in data["forms"].items():
            for q in rows:
                qstem = tokens(stem(q))
                qsh = shingles(stem(q))
                best = (0.0, 0.0, None)
                for t in train_by_task[str(q.get("task_id"))]:
                    js = jaccard(qstem, tokens(stem(t)))
                    tsh = shingles(stem(t))
                    sh = len(qsh & tsh) / max(1, min(len(qsh), len(tsh))) if qsh and tsh else 0.0
                    if max(js, sh) > max(best[0], best[1]):
                        best = (js, sh, t["id"])
                    if q.get("fingerprint") and q.get("fingerprint") == t.get("fingerprint"):
                        exact.append((form, q["id"], t["id"]))
                row = (form, q["id"], best[2], round(best[0], 3), round(best[1], 3))
                if best[0] >= 0.78 or best[1] >= 0.58:
                    severe.append(row)
                elif best[0] >= 0.62 or best[1] >= 0.42:
                    suspicious.append(row)
        held_n = sum(len(x) for x in data["forms"].values())
        suspicious_rate = len(suspicious) / max(1, held_n)
        if exact:
            findings.append(f"{name}: {len(exact)} held-out items share an exact fingerprint with training.")
            status = "FAIL"
        if severe:
            findings.append(f"{name}: {len(severe)} held-out items are near-copies of same-task training items.")
            status = "FAIL"
        if suspicious_rate > 0.08:
            findings.append(f"{name}: {suspicious_rate:.1%} of held-out items have suspicious training proximity (>8% ceiling).")
            status = "FAIL"
        metrics[name.lower()] = {
            "heldout_items": held_n,
            "exact_fingerprint_overlap": len(exact),
            "severe_near_copy": severe[:20],
            "suspicious_near_copy": suspicious[:30],
            "suspicious_rate": round(suspicious_rate, 4),
        }
    return result("11-semantic-heldout-leakage", status,
                  "Attacks held-out independence with same-task semantic and 5-gram proximity.", findings, metrics)


def option_features(q, o):
    st = set(tokens(stem(q)))
    qt = set(tokens(q.get("question") or ""))
    sit = set(tokens(q.get("situation") or ""))
    obj = set(tokens(q.get("objective") or ""))
    ot = tokens(o.get("text") or "")
    os = set(ot)
    txt = o.get("text") or ""
    return [
        len(ot),
        len(txt),
        jaccard(os, st),
        jaccard(os, qt),
        jaccard(os, sit),
        jaccard(os, obj),
        1.0 if ABS_RE.search(txt) else 0.0,
        1.0 if NEG_RE.search(txt) else 0.0,
        1.0 if CAUSAL_RE.search(txt) else 0.0,
        txt.count(","),
        txt.count(";"),
        1.0 if re.search(r"\d", txt) else 0.0,
        1.0 if re.search(r"\b(first|only|directly|exactly|explicitly|current|durable|bounded)\b", txt, re.I) else 0.0,
    ]


def train_surface_attack(qs):
    pos, neg = [], []
    for q in qs:
        if isinstance(q.get("correct"), list):
            continue
        key = keyset(q)
        for o in q.get("options", []):
            (pos if o["letter"] in key else neg).append(option_features(q, o))
    cols = list(zip(*(pos + neg)))
    means = [statistics.mean(c) for c in cols]
    stds = [statistics.pstdev(c) or 1.0 for c in cols]
    pmean = [statistics.mean(row[i] for row in pos) for i in range(len(means))]
    nmean = [statistics.mean(row[i] for row in neg) for i in range(len(means))]
    weights = [(pmean[i] - nmean[i]) / stds[i] for i in range(len(means))]
    def score(q, o):
        f = option_features(q, o)
        return sum(weights[i] * ((f[i] - means[i]) / stds[i]) for i in range(len(f)))
    return score, weights


def v12_blind_surface_key_attack():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        scorer, weights = train_surface_attack(data["train"])
        total = hit = 0
        per_form = {}
        chance_sum = 0.0
        for form, rows in data["forms"].items():
            fh = ft = 0
            fchance = 0.0
            for q in rows:
                if isinstance(q.get("correct"), list):
                    continue
                opts = q.get("options", [])
                if not opts:
                    continue
                pred = max(opts, key=lambda o: scorer(q, o))["letter"]
                fh += int(pred in keyset(q))
                ft += 1
                fchance += 1.0 / len(opts)
            hit += fh
            total += ft
            chance_sum += fchance
            per_form[form] = {
                "n": ft,
                "accuracy": round(fh / max(1, ft), 4),
                "chance": round(fchance / max(1, ft), 4),
            }
        acc = hit / max(1, total)
        chance = chance_sum / max(1, total)
        excess = acc - chance
        if total >= 40 and excess > 0.10:
            findings.append(f"{name}: blind surface-only key attack scores {acc:.1%} vs {chance:.1%} chance (+{excess:.1%}).")
            status = "FAIL"
        metrics[name.lower()] = {
            "heldout_single_answer_n": total,
            "accuracy": round(acc, 4),
            "chance": round(chance, 4),
            "excess": round(excess, 4),
            "feature_weights": [round(w, 3) for w in weights],
            "per_form": per_form,
        }
    return result("12-blind-surface-key-attack", status,
                  "Trains a content-blind option-style attacker on training and tries to guess held-out keys.", findings, metrics)


def v13_lexical_answer_markers():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        counts = defaultdict(lambda: [0, 0, set()])
        correct_options = wrong_options = 0
        for q in data["train"]:
            key = keyset(q)
            for o in q.get("options", []):
                is_key = o["letter"] in key
                correct_options += int(is_key)
                wrong_options += int(not is_key)
                for t in set(tokens(o.get("text") or "")):
                    if t in STOP or len(t) < 4:
                        continue
                    row = counts[t]
                    row[0 if is_key else 1] += 1
                    row[2].add(str(q.get("task_id")))

        candidates = []
        for t, (c, w, tasks) in counts.items():
            n = c + w
            if n < 12 or len(tasks) < 3:
                continue
            odds = ((c + 1) / (correct_options + 2)) / ((w + 1) / (wrong_options + 2))
            if odds >= 2.4:
                candidates.append((t, c, w, len(tasks), odds))

        # A training skew becomes a hard failure only if it transfers to unseen
        # single-answer items. Count cases where exactly one option contains the
        # marker; this prevents topical vocabulary from being mislabeled merely
        # because every option in one objective legitimately uses the same term.
        validated = []
        for t, c, w, task_n, odds in candidates:
            opportunities = hits = 0
            for rows in data["forms"].values():
                for q in rows:
                    if isinstance(q.get("correct"), list):
                        continue
                    containing = [
                        o["letter"] for o in q.get("options", [])
                        if t in set(tokens(o.get("text") or ""))
                    ]
                    if len(containing) != 1:
                        continue
                    opportunities += 1
                    hits += int(containing[0] in keyset(q))
            rate = hits / opportunities if opportunities else 0.0
            if opportunities >= 5 and rate >= 0.60:
                validated.append((t, c, w, task_n, round(odds, 2), opportunities, hits, round(rate, 3)))

        validated.sort(key=lambda x: (-x[7], -x[5], -x[4], x[0]))
        if len(validated) > 3:
            findings.append(
                f"{name}: {len(validated)} lexical markers generalize to held-out keys "
                f"(>=60% hit rate on >=5 unique-option opportunities; ceiling 3)."
            )
            status = "FAIL"
        metrics[name.lower()] = {
            "training_candidates": len(candidates),
            "heldout_validated_marker_count": len(validated),
            "validated_markers": validated[:25],
        }
    return result("13-lexical-answer-markers", status,
                  "Finds training answer-marker vocabulary and requires the skew to reproduce on held-out items before failing.",
                  findings, metrics)

def v14_scenario_constraint_density():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        track_metrics = {}
        groups = [("training", data["train"])] + [(f"readiness_{k}", v) for k, v in data["forms"].items()]
        for label, rows in groups:
            dec = [q for q in rows if DECISION_RE.search(q.get("question") or "")]
            one = sum(len(constraint_families(q)) >= 1 for q in dec) / max(1, len(dec))
            two = sum(len(constraint_families(q)) >= 2 for q in dec) / max(1, len(dec))
            thin = [q["id"] for q in dec if len(tokens(q.get("situation") or "")) < 14 or len(constraint_families(q)) == 0]
            track_metrics[label] = {
                "decision_items": len(dec),
                "with_1plus_constraint_family": round(one, 4),
                "with_2plus_constraint_families": round(two, 4),
                "thin_count": len(thin),
                "thin_sample": thin[:20],
            }
            floor1 = 0.90 if label.startswith("readiness") else 0.85
            floor2 = 0.55 if label.startswith("readiness") else 0.45
            if one < floor1 or two < floor2:
                findings.append(f"{name} {label}: constraint density {one:.1%} (1+) / {two:.1%} (2+) misses {floor1:.0%}/{floor2:.0%} floors.")
                status = "FAIL"
        metrics[name.lower()] = track_metrics
    return result("14-scenario-constraint-density", status,
                  "Requires decision questions to contain real interacting constraints, not decorative scenarios.", findings, metrics)


def v15_option_axis_coherence():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        rows = data["train"] + [q for form in data["forms"].values() for q in form]
        isolated, duplicate_pairs, heterogeneous = [], set(), []
        for q in rows:
            opts = q.get("options", [])
            sets = {o["letter"]: set(tokens(o.get("text") or "")) for o in opts}
            nearest = {}
            for i, a in enumerate(opts):
                scores = []
                for j, b in enumerate(opts):
                    if i == j:
                        continue
                    s = jaccard(sets[a["letter"]], sets[b["letter"]])
                    scores.append(s)
                    if s >= 0.82:
                        pair = tuple(sorted((a["letter"], b["letter"])))
                        duplicate_pairs.add((q["id"], pair[0], pair[1]))
                nearest[a["letter"]] = max(scores, default=0)
            key = keyset(q)
            key_vals = [nearest[k] for k in key if k in nearest]
            wrong_nn = [v for k, v in nearest.items() if k not in key]
            key_nn = statistics.mean(key_vals) if key_vals else 0.0
            if wrong_nn and key_nn + 0.14 < statistics.mean(wrong_nn):
                isolated.append((q["id"], round(key_nn, 2), round(statistics.mean(wrong_nn), 2)))
            lens = [len(tokens(o.get("text") or "")) for o in opts]
            if lens and statistics.mean(lens) and statistics.pstdev(lens) / statistics.mean(lens) > 0.55:
                heterogeneous.append(q["id"])
        iso_rate = len(isolated) / max(1, len(rows))
        dup_rate = len(duplicate_pairs) / max(1, len(rows))
        het_rate = len(set(heterogeneous)) / max(1, len(rows))
        if iso_rate > 0.10:
            findings.append(f"{name}: {iso_rate:.1%} of items have a correct option lexically isolated from its decision axis (>10%).")
            status = "FAIL"
        if dup_rate > 0.02:
            findings.append(f"{name}: near-duplicate option pairs occur at {dup_rate:.1%} (>2%).")
            status = "FAIL"
        if het_rate > 0.08:
            findings.append(f"{name}: {het_rate:.1%} of option sets have extreme length heterogeneity (>8%).")
            status = "FAIL"
        metrics[name.lower()] = {
            "items": len(rows),
            "key_isolation_rate": round(iso_rate, 4),
            "key_isolation_sample": isolated[:25],
            "near_duplicate_option_pairs": len(duplicate_pairs),
            "near_duplicate_rate": round(dup_rate, 4),
            "length_heterogeneity_rate": round(het_rate, 4),
            "length_heterogeneity_sample": sorted(set(heterogeneous))[:25],
        }
    return result("15-option-axis-coherence", status,
                  "Attacks odd-one-out keys, duplicate distractors, and heterogeneous option sets.", findings, metrics)


def v16_readiness_difficulty_parity():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        train_scores = [item_complexity(q) for q in data["train"]]
        train_mean = statistics.mean(train_scores)
        train_sd = statistics.pstdev(train_scores) or 1.0
        forms = {}
        zvals = []
        for form, rows in data["forms"].items():
            scores = [item_complexity(q) for q in rows]
            mean = statistics.mean(scores)
            z = (mean - train_mean) / train_sd
            zvals.append(z)
            decision_rate = sum(DECISION_RE.search(q.get("question") or "") is not None for q in rows) / max(1, len(rows))
            thin_rate = sum(len(constraint_families(q)) == 0 for q in rows) / max(1, len(rows))
            forms[form] = {
                "items": len(rows),
                "mean_complexity": round(mean, 3),
                "z_vs_training": round(z, 3),
                "decision_rate": round(decision_rate, 3),
                "zero_constraint_family_rate": round(thin_rate, 3),
            }
            if z < -0.35:
                findings.append(f"{name} readiness {form.upper()}: complexity proxy is {abs(z):.2f} SD easier than training (>0.35 SD).")
                status = "FAIL"
        if zvals and max(zvals) - min(zvals) > 0.55:
            findings.append(f"{name}: readiness-form complexity spread is {max(zvals)-min(zvals):.2f} SD (>0.55).")
            status = "FAIL"
        metrics[name.lower()] = {
            "training_mean_complexity": round(train_mean, 3),
            "training_sd": round(train_sd, 3),
            "forms": forms,
        }
    return result("16-readiness-difficulty-parity", status,
                  "Checks that unseen forms are not materially easier than training or each other.", findings, metrics)


def v17_template_entropy():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        rows = data["train"] + [q for form in data["forms"].values() for q in form]
        prefixes = Counter()
        fourgrams = Counter()
        gram_tasks = defaultdict(set)
        for q in rows:
            ts = tokens(q.get("situation") or "")
            if len(ts) >= 5:
                prefixes[tuple(ts[:5])] += 1
            seen = set(tuple(ts[i:i+4]) for i in range(max(0, len(ts)-3)))
            for g in seen:
                fourgrams[g] += 1
                gram_tasks[g].add(str(q.get("task_id")))
        top_prefix = prefixes.most_common(10)
        top_prefix_rate = (top_prefix[0][1] / len(rows)) if top_prefix else 0
        boiler = [
            (g, c, len(gram_tasks[g]))
            for g, c in fourgrams.items()
            if c / max(1, len(rows)) >= 0.035 and len(gram_tasks[g]) >= 3
        ]
        boiler.sort(key=lambda x: (-x[1], x[0]))
        if top_prefix_rate > 0.035:
            findings.append(f"{name}: top five-token scenario opening repeats in {top_prefix_rate:.1%} of items (>3.5%).")
            status = "FAIL"
        if len(boiler) > 8:
            findings.append(f"{name}: {len(boiler)} four-gram scenario templates recur across >=3 objectives (>8 ceiling).")
            status = "FAIL"
        metrics[name.lower()] = {
            "items": len(rows),
            "top_prefixes": [(" ".join(g), c) for g, c in top_prefix],
            "top_prefix_rate": round(top_prefix_rate, 4),
            "cross_objective_boilerplate_count": len(boiler),
            "boilerplate": [(" ".join(g), c, t) for g, c, t in boiler[:25]],
        }
    return result("17-template-entropy", status,
                  "Detects corpus-wide scenario templates that can be memorized as writing patterns.", findings, metrics)


def generated_bank_jsons(prefix):
    base = ROOT / prefix / "dist" / "data"
    return list(base.glob("*.json")) if base.exists() else []


def v18_assessment_isolation_attack():
    findings, metrics = [], {}
    status = "PASS"
    search_index = ROOT / "docs" / "search-index.json"
    search_text = search_index.read_text(encoding="utf-8", errors="ignore") if search_index.exists() else ""
    for name, data in TRACKS.items():
        prefix = "ccaf" if name == "Foundation" else "ccap"
        held_ids = data["held"]
        bank_files = [p for p in generated_bank_jsons(prefix) if "readiness" not in p.name]
        leaked_ids = []
        for p in bank_files:
            txt = p.read_text(encoding="utf-8", errors="ignore")
            leaked_ids.extend(qid for qid in held_ids if qid in txt)
        search_hits = [qid for qid in held_ids if qid in search_text]
        stem_hits = []
        if search_text:
            low = search_text.lower()
            for form in data["forms"].values():
                for q in form:
                    ts = tokens(q.get("situation") or "")
                    if len(ts) >= 10:
                        phrase = " ".join(ts[:10])
                        if phrase in low:
                            stem_hits.append(q["id"])
        if leaked_ids:
            findings.append(f"{name}: ordinary generated bank JSON leaks {len(set(leaked_ids))} held-out item IDs.")
            status = "FAIL"
        if search_hits or stem_hits:
            findings.append(f"{name}: general site search index exposes held-out assessment content.")
            status = "FAIL"
        metrics[name.lower()] = {
            "ordinary_bank_json_files_checked": [str(p.relative_to(ROOT)) for p in bank_files],
            "heldout_id_leaks_in_bank": sorted(set(leaked_ids))[:30],
            "heldout_id_hits_in_search_index": search_hits[:30],
            "heldout_stem_hits_in_search_index": stem_hits[:30],
        }
    return result("18-assessment-isolation-attack", status,
                  "Tries to recover held-out items from ordinary bank artifacts and the general site search index.", findings, metrics)


def v19_evidence_freshness_concentration():
    findings, metrics = [], {}
    status = "PASS"
    path = ROOT / "validation" / "architect" / "question_evidence.json"
    doc = load_json(path)
    today = date.today()
    review_dates = doc.get("reviewed_by_track", {})
    tracks = {row["track"] for row in doc.get("questions", {}).values()}
    ages = {}
    for track in sorted(tracks):
        try:
            ages[track] = (today - date.fromisoformat(review_dates.get(track, doc.get("reviewed")))).days
        except (ValueError, TypeError):
            ages[track] = 9999
        if ages[track] > 30 or ages[track] < 0:
            findings.append(f"{track}: question-evidence review age {ages[track]} days (expected 0–30).")
            status = "FAIL"
    age = max(ages.values(), default=9999)
    allowed = set(doc.get("allowed_hosts", []))
    bad_hosts = []
    for sid, source in doc.get("sources", {}).items():
        host = urlparse(source.get("url", "")).hostname or ""
        if host not in allowed or source.get("kind") != "first_party":
            bad_hosts.append((sid, host, source.get("kind")))
    if bad_hosts:
        findings.append(f"{len(bad_hosts)} evidence sources violate first-party/allowed-host policy.")
        status = "FAIL"
    by_source = Counter()
    stale_q = []
    unknown_sources = []
    for qid, row in doc.get("questions", {}).items():
        try:
            qage = (today - date.fromisoformat(row.get("verified"))).days
        except Exception:
            qage = 9999
        if qage > 45:
            stale_q.append(qid)
        for sid in row.get("source_ids", []):
            by_source[sid] += 1
            if sid not in doc.get("sources", {}):
                unknown_sources.append((qid, sid))
    if unknown_sources:
        findings.append(f"{len(unknown_sources)} question mappings reference unknown source IDs.")
        status = "FAIL"
    if stale_q:
        findings.append(f"{len(stale_q)} question-level evidence mappings are older than 45 days.")
        status = "FAIL"
    total = max(1, len(doc.get("questions", {})))
    top_sid, top_n = by_source.most_common(1)[0] if by_source else ("", 0)
    concentration = top_n / total
    if total >= 20 and concentration > 0.35:
        findings.append(f"Evidence monoculture: {top_sid} supports {concentration:.1%} of mapped questions (>35%).")
        status = "FAIL"
    metrics = {
        "review_age_days": age,
        "review_age_by_track": ages,
        "mapped_questions": total,
        "bad_sources": bad_hosts,
        "unknown_sources": unknown_sources[:20],
        "stale_question_mappings": stale_q[:30],
        "top_sources": by_source.most_common(10),
        "top_source_concentration": round(concentration, 4),
    }
    return result("19-evidence-freshness-concentration", status,
                  "Checks first-party provenance, freshness, dangling mappings, and evidence monoculture.", findings, metrics)


def v20_effective_objective_diversity():
    findings, metrics = [], {}
    status = "PASS"
    for name, data in TRACKS.items():
        by_task = defaultdict(list)
        for q in data["train"]:
            by_task[str(q.get("task_id"))].append(q)
        weak = []
        for task, rows in sorted(by_task.items()):
            signatures = {tuple(sorted(constraint_families(q))) for q in rows}
            key_concepts = []
            for q in rows:
                key = keyset(q)
                words = set()
                for o in q.get("options", []):
                    if o["letter"] in key:
                        words |= set(tokens(o.get("text") or ""))
                key_concepts.append(words)
            pair = []
            for i in range(len(key_concepts)):
                for j in range(i+1, len(key_concepts)):
                    pair.append(jaccard(key_concepts[i], key_concepts[j]))
            med_key_sim = statistics.median(pair) if pair else 0.0
            situations = {tuple(tokens(q.get("situation") or "")[:8]) for q in rows}
            if len(rows) >= 5 and (len(signatures) < 3 or len(situations) < 4 or med_key_sim > 0.42):
                weak.append({
                    "task": task,
                    "items": len(rows),
                    "constraint_signatures": len(signatures),
                    "opening_contexts": len(situations),
                    "median_key_similarity": round(med_key_sim, 3),
                })
        weak_rate = len(weak) / max(1, len(by_task))
        if weak_rate > 0.10:
            findings.append(f"{name}: {len(weak)}/{len(by_task)} objectives have low effective transfer diversity (>10% ceiling).")
            status = "FAIL"
        metrics[name.lower()] = {
            "objectives": len(by_task),
            "weak_objectives": len(weak),
            "weak_rate": round(weak_rate, 4),
            "details": weak,
        }
    return result("20-effective-objective-diversity", status,
                  "Checks that nominal per-objective item counts represent varied constraints and answer concepts.", findings, metrics)


VALIDATORS = [
    v11_semantic_heldout_leakage,
    v12_blind_surface_key_attack,
    v13_lexical_answer_markers,
    v14_scenario_constraint_density,
    v15_option_axis_coherence,
    v16_readiness_difficulty_parity,
    v17_template_entropy,
    v18_assessment_isolation_attack,
    v19_evidence_freshness_concentration,
    v20_effective_objective_diversity,
]


def main():
    results = [fn() for fn in VALIDATORS]
    summary = {
        "validators": len(results),
        "pass": sum(r["status"] == "PASS" for r in results),
        "warn": sum(r["status"] == "WARN" for r in results),
        "fail": sum(r["status"] == "FAIL" for r in results),
        "results": [{"validator": r["validator"], "status": r["status"]} for r in results],
    }
    (REPORT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    for r in results:
        (REPORT_DIR / f"{r['validator']}.json").write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")
        md = [f"# {r['validator']}", "", f"Status: **{r['status']}**", "", r["summary"], ""]
        if r["findings"]:
            md += ["## Findings", ""] + [f"- {x}" for x in r["findings"]] + [""]
        md += ["## Metrics", "", json.dumps(r["metrics"], indent=2), ""]
        (REPORT_DIR / f"{r['validator']}.md").write_text("\n".join(md), encoding="utf-8")
    for r in results:
        print(f"{r['status']:<5} {r['validator']}: {r['summary']}")
        for f in r["findings"][:4]:
            print(f"      - {f}")
    print(f"\nRed-team: {summary['pass']}/{summary['validators']} PASS, {summary['fail']} FAIL, {summary['warn']} WARN")
    return 1 if summary["fail"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

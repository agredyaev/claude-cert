#!/usr/bin/env python3
"""Ten independent validation lenses for the Architect training corpus.

Each validator loads its own inputs and does not consume another validator's
result. The aggregate command is only a runner/report writer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "utils"))

REPORT_DIR = ROOT / "validation" / "architect" / "reports"
BASELINE = ROOT / "validation" / "architect" / "official_baseline.json"


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def foundation_bank():
    import exam_data
    return exam_data.load("en")


def professional_bank():
    questions = load_json(ROOT / "ccap" / "data" / "questions.json")
    readiness = load_json(ROOT / "ccap" / "data" / "readiness_ids.json")
    heldout = set(readiness.get("ids", []))
    return [q for q in questions if q["id"] not in heldout]


def result(name, status, summary, findings=None, metrics=None):
    return {
        "validator": name,
        "status": status,
        "summary": summary,
        "findings": findings or [],
        "metrics": metrics or {},
    }


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip()).lower()


def _largest_remainder_counts(weights, total):
    raw = {str(k): total * float(v) / 100.0 for k, v in weights.items()}
    counts = {k: int(v) for k, v in raw.items()}
    remaining = total - sum(counts.values())
    order = sorted(raw, key=lambda k: (-(raw[k] - counts[k]), str(k)))
    for k in order[:remaining]:
        counts[k] += 1
    return counts


def validator_01_official_blueprint():
    base = load_json(BASELINE)
    findings, metrics = [], {}
    status = "PASS"

    for track, meta in (("Foundation", base["foundation"]), ("Professional", base["professional"])):
        p = ROOT / meta["source"]
        if not p.exists():
            findings.append(f"{track}: official snapshot missing: {p.relative_to(ROOT)}")
            status = "FAIL"
            continue
        actual = sha256(p)
        metrics[f"{track.lower()}_pdf_sha256"] = actual
        if actual != meta["source_sha256"]:
            findings.append(f"{track}: source PDF SHA-256 drifted from the reviewed snapshot.")
            status = "FAIL"

    f = load_json(ROOT / "ccaf" / "data" / "blueprint.json")
    p = load_json(ROOT / "ccap" / "data" / "objectives.json")
    for track, actual, expected in (
        ("Foundation", f["domains"], base["foundation"]["domains"]),
        ("Professional", p["domains"], base["professional"]["domains"]),
    ):
        if list(actual) != list(expected):
            findings.append(f"{track}: domain ids/order differ from official baseline.")
            status = "FAIL"
        for did, exp in expected.items():
            got = actual.get(did)
            if not got:
                continue
            if got["name"] != exp["name"]:
                findings.append(f"{track} D{did}: domain label drift: {got['name']!r} != {exp['name']!r}")
                status = "FAIL"
            if got["weight"] != exp["weight"]:
                findings.append(f"{track} D{did}: weight {got['weight']} != official {exp['weight']}.")
                status = "FAIL"
            if got["objectives"] != exp["objectives"]:
                findings.append(f"{track} D{did}: task statements/objectives drifted.")
                status = "FAIL"

    metrics["foundation_objectives"] = sum(len(v["objectives"]) for v in base["foundation"]["domains"].values())
    metrics["professional_objectives"] = sum(len(v["objectives"]) for v in base["professional"]["domains"].values())
    return result("01-official-blueprint", status,
                  "Exact exam facts, domain labels, weights, and objectives against reviewed official snapshots.",
                  findings, metrics)


def validator_02_provenance_and_scope():
    findings = []
    status = "PASS"
    paths = [
        ROOT / "ccaf" / "guide_en.md",
        ROOT / "ccap" / "guide_en.md",
        ROOT / "scripts" / "build-pages.mjs",
    ]
    text = "\n".join(p.read_text(encoding="utf-8") for p in paths)

    patterns = {
        "unsubstantiated exam equivalence": [
            r"format and difficulty match the real exam",
            r"uses the same scenarios and format",
        ],
        "community/candidate-reported content in core guides": [
            r"community-reported",
            r"candidate-reported",
            r"candidates also report",
        ],
    }
    for label, pats in patterns.items():
        count = sum(len(re.findall(pat, text, flags=re.I)) for pat in pats)
        if count:
            findings.append(f"{label}: {count} occurrence(s).")
            status = "FAIL"

    ui = (ROOT / "scripts" / "build-pages.mjs").read_text(encoding="utf-8")
    admin_terms = ["Partner Academy", "OnVUE system test", "Registered and slot booked",
                   "Workspace ready", "tier discount", "book the slot"]
    ui_hits = [term for term in admin_terms if term.lower() in ui.lower()]
    if ui_hits:
        findings.append("Training UX still contains administrative/sales material: " + ", ".join(ui_hits))
        status = "FAIL"

    return result("02-provenance-scope", status,
                  "Official exam scope is separated from training policy, community reports, and non-training material.",
                  findings, {"scanned_files": len(paths), "admin_ui_hits": len(ui_hits)})


def validator_03_exam_format_fidelity():
    base = load_json(BASELINE)
    f, p = foundation_bank(), professional_bank()
    findings = []
    status = "PASS"

    def multi(qs):
        return [q for q in qs if isinstance(q.get("correct"), list)]

    fm, pm = multi(f), multi(p)
    if not fm:
        findings.append("Foundation bank has zero multiple-response items although CCAR-F officially includes multiple-response.")
        status = "FAIL"
    if not pm:
        findings.append("Professional bank has zero multiple-response items although CCAR-P officially includes multiple-response.")
        status = "FAIL"

    # Internal training-design floors, not claims about the real exam's MC/MR
    # proportion. Learners need enough repetitions to practice select-N
    # mechanics rather than seeing the format only once.
    f_mr_rate = len(fm) / len(f) if f else 0
    p_mr_rate = len(pm) / len(p) if p else 0
    if f_mr_rate < 0.05:
        findings.append(
            f"Foundation multiple-response practice is too sparse for format training "
            f"({f_mr_rate:.1%}; internal floor 5%)."
        )
        status = "FAIL"
    if p_mr_rate < 0.10:
        findings.append(
            f"Professional multiple-response practice is too sparse for format training "
            f"({p_mr_rate:.1%}; internal floor 10%)."
        )
        status = "FAIL"

    readiness_mr = {}
    for track, rel, floor in (
        ("Foundation", "ccaf/data/readiness_ids.json", 3),
        ("Professional", "ccap/data/readiness_ids.json", 5),
    ):
        ready = load_json(ROOT / rel)
        readiness_mr[track.lower()] = {}
        for form_name, form in ready.get("forms", {}).items():
            count = int(form.get("multiple_response", 0))
            readiness_mr[track.lower()][form_name] = count
            if count < floor:
                findings.append(
                    f"{track} readiness {form_name.upper()} has only {count} multiple-response "
                    f"item(s); internal readiness floor is {floor}."
                )
                status = "FAIL"

    # Format practice should not be concentrated in a single content area.
    # These are internal coverage floors, not statements about exam weighting.
    mr_domain_metrics = {}
    raw_by_track = {
        "Foundation": load_json(ROOT / "ccaf" / "data" / "imported_en.json")
                      + load_json(ROOT / "ccaf" / "data" / "multi_en.json"),
        "Professional": load_json(ROOT / "ccap" / "data" / "questions.json"),
    }
    for track, ms, expected_domains, readiness_rel, readiness_domain_floor in (
        ("Foundation", fm, 5, "ccaf/data/readiness_ids.json", 2),
        ("Professional", pm, 7, "ccap/data/readiness_ids.json", 4),
    ):
        train_domains = sorted({str(q.get("domain")) for q in ms})
        if len(train_domains) < expected_domains:
            findings.append(
                f"{track}: multiple-response training does not cover all official domains "
                f"({len(train_domains)}/{expected_domains})."
            )
            status = "FAIL"
        by_id = {q["id"]: q for q in raw_by_track[track]}
        ready = load_json(ROOT / readiness_rel)
        form_domains = {}
        for form_name, form in ready.get("forms", {}).items():
            domains = sorted({
                str(by_id[qid].get("domain"))
                for qid in form.get("ids", [])
                if qid in by_id and isinstance(by_id[qid].get("correct"), list)
            })
            form_domains[form_name] = domains
            if len(domains) < readiness_domain_floor:
                findings.append(
                    f"{track} readiness {form_name.upper()}: MR items span only "
                    f"{len(domains)} domain(s); internal floor is {readiness_domain_floor}."
                )
                status = "FAIL"
        mr_domain_metrics[track.lower()] = {
            "training_domains": train_domains,
            "training_domain_count": len(train_domains),
            "training_expected_domains": expected_domains,
            "readiness_form_domains": form_domains,
            "readiness_domain_floor": readiness_domain_floor,
        }

    readiness_blueprint_fidelity = {}
    for track, readiness_rel, official_key in (
        ("Foundation", "ccaf/data/readiness_ids.json", "foundation"),
        ("Professional", "ccap/data/readiness_ids.json", "professional"),
    ):
        ready = load_json(ROOT / readiness_rel)
        official = base[official_key]
        domain_weights = {
            str(did): spec["weight"]
            for did, spec in official["domains"].items()
        }
        expected_tasks = {
            f"{did}.{i}"
            for did, spec in official["domains"].items()
            for i, _ in enumerate(spec["objectives"], 1)
        }
        form_metrics = {}
        for form_name, form in ready.get("forms", {}).items():
            total_items = int(form.get("items", official["items"]))
            expected_domains = _largest_remainder_counts(domain_weights, total_items)
            actual_domains = {str(k): int(v) for k, v in form.get("per_domain", {}).items()}
            covered_tasks = {
                str(tid) for tid, count in form.get("per_objective", {}).items()
                if int(count) >= 1
            }
            missing_tasks = sorted(expected_tasks - covered_tasks)
            domain_match = actual_domains == expected_domains
            if not domain_match:
                findings.append(
                    f"{track} readiness {form_name.upper()}: domain allocation "
                    f"{actual_domains} does not match official-weight largest-remainder "
                    f"allocation {expected_domains}."
                )
                status = "FAIL"
            if missing_tasks:
                findings.append(
                    f"{track} readiness {form_name.upper()}: missing official task coverage "
                    f"for {missing_tasks}."
                )
                status = "FAIL"
            form_metrics[form_name] = {
                "items": total_items,
                "expected_per_domain": expected_domains,
                "actual_per_domain": actual_domains,
                "domain_allocation_matches": domain_match,
                "official_tasks_expected": len(expected_tasks),
                "official_tasks_covered": len(covered_tasks & expected_tasks),
                "missing_official_tasks": missing_tasks,
            }
        readiness_blueprint_fidelity[track.lower()] = form_metrics

    for track, ms in (("Foundation", fm), ("Professional", pm)):
        for q in ms:
            key = q.get("correct") or []
            if q.get("select") != len(key):
                findings.append(f"{track} {q.get('id')}: select count does not match key.")
                status = "FAIL"
            if not re.search(r"\bselect\s+(?:\d+|one|two|three|four|five)\b", q.get("question", ""), re.I):
                findings.append(f"{track} {q.get('id')}: multiple-response stem does not state selection count.")
                status = "FAIL"

    return result("03-exam-format", status,
                  "Question-format coverage, MC/MR practice floors, and readiness-form fidelity to official weights/tasks.",
                  findings, {
                      "foundation_items": len(f),
                      "foundation_multi": len(fm),
                      "foundation_multi_pct": round(len(fm) / len(f) * 100, 1) if f else 0,
                      "foundation_multi_training_floor_pct": 5.0,
                      "professional_items": len(p),
                      "professional_multi": len(pm),
                      "professional_multi_pct": round(len(pm) / len(p) * 100, 1) if p else 0,
                      "professional_multi_training_floor_pct": 10.0,
                      "readiness_multiple_response": readiness_mr,
                      "foundation_readiness_mr_floor": 3,
                      "professional_readiness_mr_floor": 5,
                      "mr_domain_coverage": mr_domain_metrics,
                      "readiness_blueprint_fidelity": readiness_blueprint_fidelity,
                      "foundation_official_items": base["foundation"]["items"],
                      "professional_official_items": base["professional"]["items"],
                  })


def validator_04_objective_coverage():
    base = load_json(BASELINE)
    f, p = foundation_bank(), professional_bank()
    findings = []
    status = "PASS"

    for track, qs, domains, guide_path in (
        ("Foundation", f, base["foundation"]["domains"], ROOT / "ccaf" / "guide_en.md"),
        ("Professional", p, base["professional"]["domains"], ROOT / "ccap" / "guide_en.md"),
    ):
        guide = guide_path.read_text(encoding="utf-8")
        counts = Counter((str(q.get("domain")), q.get("objective")) for q in qs)
        vals = []
        for did, d in domains.items():
            for obj in d["objectives"]:
                n = counts[(did, obj)]
                vals.append(n)
                if n == 0:
                    findings.append(f"{track} D{did}: no question covers {obj!r}.")
                    status = "FAIL"
                if obj not in guide:
                    findings.append(f"{track} D{did}: objective absent verbatim from study guide: {obj!r}.")
                    status = "FAIL"
        if vals and min(vals) < 5:
            findings.append(f"{track}: some objectives have fewer than 5 practice items (min={min(vals)}).")
            status = "FAIL"

    ontology_path = ROOT / "validation" / "architect" / "knowledge_ontology.json"
    ontology_metrics = {}
    if not ontology_path.exists():
        findings.append("Generated Architect knowledge ontology is missing.")
        status = "FAIL"
    else:
        ontology_doc = load_json(ontology_path)
        if int(ontology_doc.get("version", 0)) < 3:
            findings.append("Generated ontology is older than v3 and lacks resolved reasoning/transfer evidence.")
            status = "FAIL"
        ontology = ontology_doc.get("tracks", {})
        taxonomy = ontology_doc.get("reasoning_taxonomy", {})
        known_rules = set(taxonomy.get("decision_rules", {}))
        known_traps = set(taxonomy.get("trap_families", {}))
        if not known_rules or not known_traps:
            findings.append("Generated ontology is missing the decision-rule / trap taxonomy.")
            status = "FAIL"
        for code, expected_count in (("CCAR-F", 30), ("CCAR-P", 38)):
            track = ontology.get(code, {})
            tasks = [task for domain in track.get("domains", {}).values() for task in domain.get("tasks", [])]
            if len(tasks) != expected_count:
                findings.append(f"{code}: ontology has {len(tasks)} official tasks; expected {expected_count}.")
                status = "FAIL"
            no_sources = [task.get("id") for task in tasks if not task.get("sources")]
            no_training = [task.get("id") for task in tasks if task.get("questions", {}).get("training", 0) < 5]
            no_held = [task.get("id") for task in tasks if task.get("questions", {}).get("held_out", 0) < 1]
            no_rules = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("decision_rule_ids")]
            no_traps = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("trap_family_ids")]
            no_hinges = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("decision_hinges")]
            no_failure_modes = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("failure_modes")]
            no_trap_tells = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("trap_tells")]
            no_primary_rules = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("primary_decision_rule_ids")]
            no_primary_traps = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("primary_trap_family_ids")]
            no_primary_hinges = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("primary_decision_hinges")]
            no_primary_failure_modes = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("primary_failure_modes")]
            no_primary_trap_tells = [task.get("id") for task in tasks if not task.get("reasoning", {}).get("primary_trap_tells")]
            unresolved_rules = [
                task.get("id") for task in tasks
                if len(task.get("reasoning", {}).get("decision_rules", []))
                != len(task.get("reasoning", {}).get("decision_rule_ids", []))
            ]
            unresolved_traps = [
                task.get("id") for task in tasks
                if len(task.get("reasoning", {}).get("trap_families", []))
                != len(task.get("reasoning", {}).get("trap_family_ids", []))
            ]
            unresolved_primary_rules = [
                task.get("id") for task in tasks
                if len(task.get("reasoning", {}).get("primary_decision_rules", []))
                != len(task.get("reasoning", {}).get("primary_decision_rule_ids", []))
            ]
            unresolved_primary_traps = [
                task.get("id") for task in tasks
                if len(task.get("reasoning", {}).get("primary_trap_families", []))
                != len(task.get("reasoning", {}).get("primary_trap_family_ids", []))
            ]
            no_transfer = []
            for task in tasks:
                evidence = task.get("transfer_evidence", {})
                if evidence.get("held_out_item_count", 0) < 1:
                    no_transfer.append(task.get("id"))
                    continue
                if code == "CCAR-F" and not evidence.get("scenario_family_ids"):
                    no_transfer.append(task.get("id"))
                if code == "CCAR-P" and not evidence.get("capstone_artifact_ids"):
                    no_transfer.append(task.get("id"))
            unknown_rules = sorted({
                rid for task in tasks
                for rid in task.get("reasoning", {}).get("decision_rule_ids", [])
                if rid not in known_rules
            })
            unknown_traps = sorted({
                tid for task in tasks
                for tid in task.get("reasoning", {}).get("trap_family_ids", [])
                if tid not in known_traps
            })
            if no_sources:
                findings.append(f"{code}: ontology tasks without official/current sources: {no_sources}.")
                status = "FAIL"
            if no_training:
                findings.append(f"{code}: ontology tasks with fewer than five training items: {no_training}.")
                status = "FAIL"
            if no_held:
                findings.append(f"{code}: ontology tasks missing held-out evidence: {no_held}.")
                status = "FAIL"
            if no_rules:
                findings.append(f"{code}: ontology tasks without decision rules: {no_rules}.")
                status = "FAIL"
            if no_traps:
                findings.append(f"{code}: ontology tasks without trap families: {no_traps}.")
                status = "FAIL"
            if no_hinges:
                findings.append(f"{code}: ontology tasks without resolved decision hinges: {no_hinges}.")
                status = "FAIL"
            if no_failure_modes:
                findings.append(f"{code}: ontology tasks without resolved failure modes: {no_failure_modes}.")
                status = "FAIL"
            if no_trap_tells:
                findings.append(f"{code}: ontology tasks without resolved trap tells: {no_trap_tells}.")
                status = "FAIL"
            if no_primary_rules:
                findings.append(f"{code}: ontology tasks without primary decision rules: {no_primary_rules}.")
                status = "FAIL"
            if no_primary_traps:
                findings.append(f"{code}: ontology tasks without primary trap families: {no_primary_traps}.")
                status = "FAIL"
            if no_primary_hinges:
                findings.append(f"{code}: ontology tasks without primary decision hinges: {no_primary_hinges}.")
                status = "FAIL"
            if no_primary_failure_modes:
                findings.append(f"{code}: ontology tasks without primary failure modes: {no_primary_failure_modes}.")
                status = "FAIL"
            if no_primary_trap_tells:
                findings.append(f"{code}: ontology tasks without primary trap tells: {no_primary_trap_tells}.")
                status = "FAIL"
            if unresolved_rules:
                findings.append(f"{code}: ontology tasks have unresolved decision-rule details: {unresolved_rules}.")
                status = "FAIL"
            if unresolved_traps:
                findings.append(f"{code}: ontology tasks have unresolved trap-family details: {unresolved_traps}.")
                status = "FAIL"
            if unresolved_primary_rules:
                findings.append(f"{code}: ontology tasks have unresolved primary decision-rule details: {unresolved_primary_rules}.")
                status = "FAIL"
            if unresolved_primary_traps:
                findings.append(f"{code}: ontology tasks have unresolved primary trap-family details: {unresolved_primary_traps}.")
                status = "FAIL"
            if no_transfer:
                findings.append(f"{code}: ontology tasks without transfer/held-out evidence: {no_transfer}.")
                status = "FAIL"
            if unknown_rules:
                findings.append(f"{code}: ontology references unknown decision rules: {unknown_rules}.")
                status = "FAIL"
            if unknown_traps:
                findings.append(f"{code}: ontology references unknown trap families: {unknown_traps}.")
                status = "FAIL"
            ontology_metrics[code] = {
                "tasks": len(tasks),
                "min_training_per_task": min((task["questions"]["training"] for task in tasks), default=0),
                "min_held_out_per_task": min((task["questions"]["held_out"] for task in tasks), default=0),
                "tasks_without_sources": len(no_sources),
                "tasks_without_decision_rules": len(no_rules),
                "tasks_without_trap_families": len(no_traps),
                "tasks_without_decision_hinges": len(no_hinges),
                "tasks_without_failure_modes": len(no_failure_modes),
                "tasks_without_trap_tells": len(no_trap_tells),
                "tasks_without_primary_decision_rules": len(no_primary_rules),
                "tasks_without_primary_trap_families": len(no_primary_traps),
                "tasks_without_primary_decision_hinges": len(no_primary_hinges),
                "tasks_without_primary_failure_modes": len(no_primary_failure_modes),
                "tasks_without_primary_trap_tells": len(no_primary_trap_tells),
                "max_primary_decision_rules_per_task": max((len(task.get("reasoning", {}).get("primary_decision_rule_ids", [])) for task in tasks), default=0),
                "max_primary_trap_families_per_task": max((len(task.get("reasoning", {}).get("primary_trap_family_ids", [])) for task in tasks), default=0),
                "tasks_without_transfer_evidence": len(no_transfer),
                "decision_rules_used": len({rid for task in tasks for rid in task.get("reasoning", {}).get("decision_rule_ids", [])}),
                "trap_families_used": len({tid for task in tasks for tid in task.get("reasoning", {}).get("trap_family_ids", [])}),
            }

    return result("04-objective-coverage", status,
                  "Every official task statement/objective has material, resolved reasoning/failure modes, transfer practice, held-out evidence, and source coverage.",
                  findings, {
                      "foundation_mapped": sum(bool(q.get("objective")) for q in f),
                      "professional_mapped": sum(bool(q.get("objective")) for q in p),
                      "ontology": ontology_metrics,
                  })


def _key_errors(qs):
    errors = []
    for q in qs:
        opts = q.get("options") or []
        letters = [o.get("letter") for o in opts]
        expected_letters = [chr(ord("A") + i) for i in range(len(opts))]
        if letters != expected_letters:
            errors.append(f"{q.get('id')}: non-sequential option letters {letters}")
        flagged = sorted(o["letter"] for o in opts if o.get("correct"))
        key = sorted(q["correct"]) if isinstance(q.get("correct"), list) else [q.get("correct")]
        if flagged != key:
            errors.append(f"{q.get('id')}: key {key} != correct flags {flagged}")
        if q.get("select", len(key)) != len(key):
            errors.append(f"{q.get('id')}: select count != key size")
        if any(k not in letters for k in key):
            errors.append(f"{q.get('id')}: key points outside options")
    return errors


def validator_05_key_integrity_and_defensibility():
    f, p = foundation_bank(), professional_bank()
    all_f = (
        load_json(ROOT / "ccaf" / "data" / "imported_en.json")
        + load_json(ROOT / "ccaf" / "data" / "multi_en.json")
    )
    all_p = load_json(ROOT / "ccap" / "data" / "questions.json")
    f_held_ids = set(load_json(ROOT / "ccaf" / "data" / "readiness_ids.json").get("ids", []))
    p_held_ids = set(load_json(ROOT / "ccap" / "data" / "readiness_ids.json").get("ids", []))
    findings = []
    errors = _key_errors(f) + _key_errors(p)
    status = "FAIL" if errors else "PASS"
    findings.extend(errors[:50])

    sensitive_terms = [
        "updatedToolOutput", "updatedMCPToolOutput", ".claude/commands/",
        "allowedTools", "bypassPermissions", "Message Batches API", "--resume",
        "--bare", "fork_session", "tool_choice", "Agent tool",
    ]
    corpus = "\n".join([
        (ROOT / "ccaf" / "guide_en.md").read_text(encoding="utf-8"),
        (ROOT / "ccaf" / "data" / "imported_en.json").read_text(encoding="utf-8"),
        (ROOT / "ccap" / "guide_en.md").read_text(encoding="utf-8"),
        (ROOT / "ccap" / "data" / "questions.json").read_text(encoding="utf-8"),
    ])
    sensitive = {t: corpus.count(t) for t in sensitive_terms if corpus.count(t)}

    review_path = ROOT / "validation" / "architect" / "current_docs_review.md"
    required_review_markers = [
        "Reviewed: 2026-11-03",
        "Message Batches API",
        "Tool choice",
        "Agent SDK subagents",
        "Agent SDK hooks",
        "Agent SDK permissions",
        "Claude Code skills and custom commands",
        "Claude Code sessions",
        "Claude Code bare mode",
        "Model specifications",
        "Claude Code extension selection",
        "Prompting / agentic best practices",
        "MCP 2026-07-28 specification",
    ]
    review_ok = review_path.exists()
    review_text = review_path.read_text(encoding="utf-8") if review_ok else ""
    missing_markers = [m for m in required_review_markers if m not in review_text]
    if not review_ok or missing_markers:
        findings.append("Current-product documentation review is missing or incomplete.")
        status = "FAIL"

    source_matrix_path = ROOT / "validation" / "architect" / "source_matrix.json"
    source_matrix_ok = source_matrix_path.exists()
    source_matrix_missing = []
    non_official_sources = []
    if source_matrix_ok:
        matrix = load_json(source_matrix_path)
        allowed_hosts = (
            "https://anthropic-partners.skilljar.com/",
            "https://platform.claude.com/",
            "https://code.claude.com/",
            "https://www.anthropic.com/",
            "https://modelcontextprotocol.io/",
        )
        for track, blueprint_path in (
            ("foundation", ROOT / "ccaf" / "data" / "blueprint.json"),
            ("professional", ROOT / "ccap" / "data" / "objectives.json"),
        ):
            blueprint_domains = load_json(blueprint_path)["domains"]
            mapped = matrix.get(track, {}).get("domains", {})
            for did in blueprint_domains:
                entry = mapped.get(str(did))
                if not entry or not entry.get("sources"):
                    source_matrix_missing.append(f"{track}:D{did}")
                    continue
                for url in entry["sources"]:
                    if not url.startswith(allowed_hosts):
                        non_official_sources.append(url)
    else:
        source_matrix_missing.append("source_matrix.json")

    if source_matrix_missing or non_official_sources:
        findings.append("Official-source coverage matrix is missing, incomplete, or contains non-official sources.")
        status = "FAIL"

    volatile_patterns = {
        "cli_flag": (re.compile(
            r"(?<![\w])--(?:resume|continue|fork-session|bare|output-format|json-schema|"
            r"max-turns|debug|plugin-dir|mcp-config|append-system-prompt|settings|"
            r"allowedTools|disallowedTools|dangerously-skip-permissions|permission-mode|"
            r"add-dir|model|verbose)\b", re.I), 2),
        "env_var": (re.compile(
            r"\b(?:ANTHROPIC_[A-Z0-9_]+|CLAUDE[A-Z0-9_]*_[A-Z0-9_]+|OTEL_[A-Z0-9_]+|"
            r"MCP_[A-Z0-9_]+|NODE_EXTRA_CA_CERTS|MAX_THINKING_TOKENS|DISABLE_[A-Z0-9_]+|"
            r"DO_NOT_TRACK|SLASH_COMMAND_TOOL_CHAR_BUDGET)\b"), 2),
        "api_field": (re.compile(
            r"\b(?:stop_reason|stop_details|tool_choice|cache_control|input_type|"
            r"defer_loading|allowedTools|updatedToolOutput|updatedMCPToolOutput|"
            r"fork_session|bypassPermissions|permission_mode)\b", re.I), 2),
        "operational_limit": (re.compile(
            r"\b\d+(?:\.\d+)?\s*(?:MB|GB|KB|tokens?|hours?|minutes?|seconds?|"
            r"requests?|%|percent)\b", re.I), 2),
        "versioned_model": (re.compile(
            r"\b(?:Claude[- ]?(?:[0-9]|Opus|Sonnet|Haiku|Fable|Mythos)"
            r"[A-Za-z0-9. -]*\d[A-Za-z0-9. -]*|"
            r"claude-(?!code\b)[a-z0-9.-]*\d[a-z0-9.-]*)\b", re.I), 2),
        "model_pricing": (re.compile(
            r"(?:\b(?:priced?|pricing|costs?)\b[^\n]{0,100}\$\d|"
            r"\$\d[^\n]{0,100}\b(?:MTok|million\s+(?:input|output)?\s*tokens?)\b)",
            re.I), 2),
        "model_lifecycle": (re.compile(
            r"\b(?:deprecated|retired|retirement)\b[^\n]{0,100}\b20\d{2}\b",
            re.I), 2),
        "tool_catalog_threshold": (re.compile(
            r"\b(?:accuracy|selection|performance|reliability)[^\n]{0,80}"
            r"(?:at|above|over|beyond|after|around|approximately)\s+\d+\s+tools?\b|"
            r"\b(?:at|above|over|beyond|after|around|approximately)\s+\d+\s+tools?"
            r"[^\n]{0,80}(?:accuracy|selection|performance|reliability|degrad|limit)",
            re.I), 2),
        "product_setting": (re.compile(
            r"\b(?:claudeMdExcludes|autoMemoryEnabled|dontAsk|additionalDirectories|"
            r"respectGitignore|allowManagedHooksOnly|allowManagedMcpServersOnly|"
            r"disableSideloadFlags|enabledPlugins|permissions\.defaultMode)\b",
            re.I), 2),
    }
    volatile_metrics = {}
    critical_volatile = []
    for track_name, questions, held_ids in (
        ("foundation", all_f, f_held_ids),
        ("professional", all_p, p_held_ids),
    ):
        review = []
        critical = []
        for q in questions:
            correct_text = " ".join(
                o.get("text", "") for o in q.get("options", []) if o.get("correct")
            )
            hits = [name for name, (pattern, _) in volatile_patterns.items()
                    if pattern.search(correct_text)]
            score = sum(volatile_patterns[name][1] for name in hits)
            split = "held_out" if q.get("id") in held_ids else "training"
            if score >= 3:
                critical.append({"id": q.get("id"), "task_id": q.get("task_id"),
                                 "score": score, "signals": hits, "split": split})
            elif score == 2:
                review.append({"id": q.get("id"), "task_id": q.get("task_id"),
                               "signals": hits, "split": split})
        review_share = len(review) / len(questions) if questions else 0
        training_count = sum(q.get("id") not in held_ids for q in questions)
        held_count = sum(q.get("id") in held_ids for q in questions)
        training_review = [item for item in review if item["split"] == "training"]
        held_review = [item for item in review if item["split"] == "held_out"]
        volatile_metrics[track_name] = {
            "total_scored_questions": len(questions),
            "training_questions": training_count,
            "held_out_questions": held_count,
            "critical_count": len(critical),
            "review_count": len(review),
            "review_share": round(review_share, 4),
            "training_review_count": len(training_review),
            "training_review_share": round(len(training_review) / max(1, training_count), 4),
            "held_out_review_count": len(held_review),
            "held_out_review_share": round(len(held_review) / max(1, held_count), 4),
            "internal_review_share_ceiling": 0.10,
            "critical": critical,
            "review": review,
            "review_sample": review[:40],
        }
        if review_share > 0.10:
            findings.append(
                f"{track_name}: volatile product-sensitive keys are {review_share:.1%} of "
                "the complete scored corpus; internal ceiling is 10%."
            )
            status = "FAIL"
        critical_volatile.extend((track_name, item) for item in critical)

    # Compound volatile claims are not forbidden outright: a small amount of
    # current-product practice is useful. They are, however, held to the same
    # question-level first-party evidence contract as ordinary volatile keys.
    # Missing/stale evidence below is therefore a hard failure.

    # Product-sensitive keys need question-level first-party evidence, not merely
    # a domain-level source list. This is traceability, not automatic truth:
    # when first-party pages conflict, the exact claim must be rewritten or removed.
    evidence_path = ROOT / "validation" / "architect" / "question_evidence.json"
    evidence_metrics = {
        "required": sum(
            v["review_count"] + v["critical_count"] for v in volatile_metrics.values()
        ),
        "covered": 0,
        "missing": [],
        "invalid": [],
        "extra": [],
    }
    if not evidence_path.exists():
        findings.append("Question-level evidence map is missing.")
        status = "FAIL"
    else:
        evidence = load_json(evidence_path)
        evidence_sources = evidence.get("sources", {})
        evidence_questions = evidence.get("questions", {})
        evidence_reviewed_by_track = evidence.get("reviewed_by_track", {})
        allowed_evidence_hosts = set(evidence.get("allowed_hosts", []))
        expected = {}
        critical_ids = set()
        for track_name, data in volatile_metrics.items():
            for item in data["review"] + data["critical"]:
                expected[item["id"]] = (track_name, str(item["task_id"]))
            critical_ids.update(item["id"] for item in data["critical"])
        evidence_metrics["critical_required"] = len(critical_ids)

        invalid_sources = []
        for sid, source in evidence_sources.items():
            url = source.get("url", "")
            host = urlparse(url).hostname
            if (
                source.get("kind") != "first_party"
                or urlparse(url).scheme != "https"
                or host not in allowed_evidence_hosts
            ):
                invalid_sources.append(sid)

        for qid, (track_name, task_id) in expected.items():
            entry = evidence_questions.get(qid)
            if not entry:
                evidence_metrics["missing"].append(qid)
                continue
            reasons = []
            if entry.get("track") != track_name:
                reasons.append(f"track={entry.get('track')!r}")
            if str(entry.get("task_id")) != task_id:
                reasons.append(f"task_id={entry.get('task_id')!r}")
            source_ids = entry.get("source_ids") or []
            if not source_ids:
                reasons.append("no source_ids")
            unknown = [sid for sid in source_ids if sid not in evidence_sources]
            if unknown:
                reasons.append(f"unknown sources={unknown}")
            evidence_reviewed = evidence_reviewed_by_track.get(track_name, evidence.get("reviewed"))
            if entry.get("verified") != evidence_reviewed:
                reasons.append(
                    f"verified={entry.get('verified')!r} != review={evidence_reviewed!r}"
                )
            if not (entry.get("claim_scope") or "").strip():
                reasons.append("empty claim_scope")
            if reasons:
                evidence_metrics["invalid"].append({"id": qid, "reasons": reasons})
            else:
                evidence_metrics["covered"] += 1

        evidence_metrics["extra"] = sorted(set(evidence_questions) - set(expected))
        evidence_metrics["critical_covered"] = sum(
            qid in evidence_questions
            and not any(item.get("id") == qid for item in evidence_metrics["invalid"])
            for qid in critical_ids
        )
        if invalid_sources:
            evidence_metrics["invalid_sources"] = invalid_sources

        if (
            evidence_metrics["missing"]
            or evidence_metrics["invalid"]
            or evidence_metrics["extra"]
            or invalid_sources
            or evidence_metrics["covered"] != evidence_metrics["required"]
        ):
            findings.append(
                "Question-level evidence coverage is incomplete or invalid "
                f"({evidence_metrics['covered']}/{evidence_metrics['required']} covered)."
            )
            status = "FAIL"

    # Architect training may include concrete product mechanisms, but direct
    # memorization of flags/env-vars/settings should remain a small minority.
    # Separate "implementation-specific" keys (allowed, reportable) from the
    # narrower exact-recall shape (hard-gated). These are internal curriculum
    # metrics, not claims about the real exam's question distribution.
    flag_re = re.compile(r"--[a-z][a-z0-9_-]+")
    env_re = re.compile(r"\b[A-Z][A-Z0-9_]{4,}\b")
    path_re = re.compile(
        r"(?:~?/)?\.claude/[A-Za-z0-9_./*-]+|"
        r"\bCLAUDE(?:\.local)?\.md\b|\bSKILL\.md\b"
    )
    named_impl_re = re.compile(
        r"\b(?:ROUGE-L|TRACEPARENT|session_id|tool_choice|"
        r"allowManaged[A-Za-z]+|allowedMcpServers)\b"
    )
    recall_stem_re = re.compile(
        r"\b(which|what|where|how)\b.{0,80}\b"
        r"(flag|environment variable|env var|setting|configuration|parameter|"
        r"header|field|attribute|managed setting|file|path|value|condition|"
        r"frontmatter|mechanism|fix)\b|"
        r"\bwhich of the following statements\b",
        re.I,
    )
    product_recall_metrics = {}
    for track_name, questions in (
        ("foundation", foundation_bank()),
        ("professional", professional_bank()),
    ):
        implementation_specific = []
        exact_recall = []
        for q in questions:
            correct_text = " ".join(
                o.get("text", "") for o in q.get("options", []) if o.get("correct")
            )
            specific = any((
                flag_re.search(correct_text),
                env_re.search(correct_text),
                path_re.search(correct_text),
                named_impl_re.search(correct_text),
            ))
            if not specific:
                continue
            implementation_specific.append(q.get("id"))
            if recall_stem_re.search(q.get("question", "")):
                exact_recall.append(q.get("id"))

        implementation_share = len(implementation_specific) / max(1, len(questions))
        exact_recall_share = len(exact_recall) / max(1, len(questions))
        product_recall_metrics[track_name] = {
            "implementation_specific_count": len(implementation_specific),
            "implementation_specific_share": round(implementation_share, 4),
            "implementation_specific_share_ceiling": 0.05,
            "implementation_specific_sample": implementation_specific[:40],
            "exact_recall_count": len(exact_recall),
            "exact_recall_share": round(exact_recall_share, 4),
            "exact_recall_share_ceiling": 0.01,
            "exact_recall_items": exact_recall[:40],
        }
        if implementation_share > 0.05:
            findings.append(
                f"{track_name.title()}: implementation-specific answer keys are "
                f"{implementation_share:.1%} of training; internal ceiling is 5%."
            )
            status = "FAIL"
        if exact_recall_share > 0.01:
            findings.append(
                f"{track_name.title()}: direct flag/env-var/setting recall is "
                f"{exact_recall_share:.1%} of training; internal ceiling is 1%."
            )
            status = "FAIL"

    # Held-out forms need the same protection against turning readiness into a
    # product-memory quiz. Because each form is only 60/63 items, use a looser
    # implementation-specific ceiling while keeping direct exact recall rare.
    heldout_recall_specs = {
        "foundation": (
            load_json(ROOT / "ccaf" / "data" / "imported_en.json")
            + load_json(ROOT / "ccaf" / "data" / "multi_en.json"),
            load_json(ROOT / "ccaf" / "data" / "readiness_ids.json"),
        ),
        "professional": (
            load_json(ROOT / "ccap" / "data" / "questions.json"),
            load_json(ROOT / "ccap" / "data" / "readiness_ids.json"),
        ),
    }
    heldout_impl_ceiling = 0.10
    heldout_exact_ceiling = 0.02
    for track_name, (all_questions, readiness) in heldout_recall_specs.items():
        by_id = {q.get("id"): q for q in all_questions}
        form_metrics = {}
        for form_name, form in readiness.get("forms", {}).items():
            form_questions = [
                by_id[qid] for qid in form.get("ids", []) if qid in by_id
            ]
            implementation_specific = []
            exact_recall = []
            for q in form_questions:
                correct_text = " ".join(
                    o.get("text", "")
                    for o in q.get("options", [])
                    if o.get("correct")
                )
                specific = any((
                    flag_re.search(correct_text),
                    env_re.search(correct_text),
                    path_re.search(correct_text),
                    named_impl_re.search(correct_text),
                ))
                if not specific:
                    continue
                implementation_specific.append(q.get("id"))
                if recall_stem_re.search(q.get("question", "")):
                    exact_recall.append(q.get("id"))

            impl_share = len(implementation_specific) / max(1, len(form_questions))
            recall_share = len(exact_recall) / max(1, len(form_questions))
            form_metrics[form_name] = {
                "items": len(form_questions),
                "implementation_specific_count": len(implementation_specific),
                "implementation_specific_share": round(impl_share, 4),
                "implementation_specific_share_ceiling": heldout_impl_ceiling,
                "implementation_specific_items": implementation_specific[:30],
                "exact_recall_count": len(exact_recall),
                "exact_recall_share": round(recall_share, 4),
                "exact_recall_share_ceiling": heldout_exact_ceiling,
                "exact_recall_items": exact_recall[:30],
            }
            label = f"{track_name.title()} readiness {form_name.upper()}"
            if impl_share > heldout_impl_ceiling:
                findings.append(
                    f"{label}: implementation-specific answer keys are "
                    f"{impl_share:.1%}; held-out ceiling is "
                    f"{heldout_impl_ceiling:.0%}."
                )
                status = "FAIL"
            if recall_share > heldout_exact_ceiling:
                findings.append(
                    f"{label}: direct flag/env-var/setting recall is "
                    f"{recall_share:.1%}; held-out ceiling is "
                    f"{heldout_exact_ceiling:.0%}."
                )
                status = "FAIL"

        product_recall_metrics[track_name]["heldout_forms"] = form_metrics
        product_recall_metrics[track_name][
            "heldout_implementation_specific_share_ceiling"
        ] = heldout_impl_ceiling
        product_recall_metrics[track_name][
            "heldout_exact_recall_share_ceiling"
        ] = heldout_exact_ceiling

    stale_patterns = {
        "legacy Task tool": r"subagent invocation tool, Task|Task tool spawns subagents|allowedTools[^\\n]{0,80}\\\"Task\\\"",
        "false bare-mode claim": r"No --bare flag exists",
        "stale batch absolute": r"does not support multi-turn tool calling",
        "stale subagent forcing": r"tool_choice parameter to that subagent|@code-reviewer",
    }
    stale_hits = {}
    for label, pattern in stale_patterns.items():
        n = len(re.findall(pattern, corpus, flags=re.I))
        if n:
            stale_hits[label] = n
            findings.append(f"{label}: {n} stale occurrence(s).")
            status = "FAIL"

    return result("05-key-defensibility", status,
                  "Answer-key integrity, current-document freshness, and limits on brittle implementation recall.",
                  findings, {
                      "structural_errors": len(errors),
                      "sensitive_term_occurrences": sensitive,
                      "current_docs_review": review_ok and not missing_markers,
                      "missing_review_markers": missing_markers,
                      "source_matrix": source_matrix_ok and not source_matrix_missing and not non_official_sources,
                      "source_matrix_missing": source_matrix_missing,
                      "non_official_sources": non_official_sources,
                      "stale_hits": stale_hits,
                      "volatile_claims": volatile_metrics,
                      "question_evidence": evidence_metrics,
                      "product_recall": product_recall_metrics,
                  })


def validator_06_distractor_quality():
    findings = []
    status = "PASS"
    metrics = {}
    stop = {
        "the", "a", "an", "and", "or", "to", "of", "in", "for", "is", "are",
        "with", "that", "this", "which", "what", "how", "should", "would",
        "could", "as", "by", "from", "on", "at", "be", "it", "its", "their",
        "your", "using", "use", "into", "when", "where", "who", "why",
    }
    absolute_re = re.compile(
        r"\b(always|never|only|must|entirely|completely|guarantee[sd]?|"
        r"impossible|regardless|all cases|every time)\b",
        re.I,
    )
    giveaway_re = re.compile(
        r"\b(all of the above|none of the above|obviously|clearly the best|"
        r"obviously correct|obviously wrong)\b",
        re.I,
    )
    cartoon_re = re.compile(
        r"\b(ignore|disable|bypass|skip|never|always|hardcode|hard-code|randomly|"
        r"entire|completely|unlimited|no validation|without validation|without "
        r"checking|without review|blindly|regardless)\b",
        re.I,
    )

    def content_tokens(text):
        return [
            token for token in re.findall(r"[a-z0-9_]+", (text or "").lower())
            if len(token) > 2 and token not in stop
        ]

    for name, qs in (("Foundation", foundation_bank()), ("Professional", professional_bank())):
        singles = [q for q in qs if isinstance(q.get("correct"), str)]
        multis = [q for q in qs if isinstance(q.get("correct"), list)]
        letters = Counter(q["correct"] for q in singles)
        n = len(singles)
        expected = n / 4 if n else 0
        max_dev = max((abs(letters[x] - expected) / expected for x in "ABCD"), default=0)

        mr_opportunities = Counter()
        mr_correct = Counter()
        mr_key_sets = Counter()
        mr_select_sizes = Counter()
        for q in multis:
            mr_select_sizes[len(q.get("correct", []))] += 1
            mr_key_sets["".join(q.get("correct", []))] += 1
            for option in q.get("options", []):
                letter = option.get("letter")
                mr_opportunities[letter] += 1
                if option.get("correct"):
                    mr_correct[letter] += 1
        mr_letter_rates = {
            letter: mr_correct[letter] / max(1, mr_opportunities[letter])
            for letter in sorted(mr_opportunities)
        }
        mr_rate_spread = (
            max(mr_letter_rates.values()) - min(mr_letter_rates.values())
            if mr_letter_rates else 0
        )
        mr_max_key_share = (
            max(mr_key_sets.values()) / len(multis) if multis and mr_key_sets else 0
        )

        ratios = []
        duplicate_options = 0
        unique_longest = 0
        unique_shortest = 0
        stem_overlap_top = 0
        absolute_correct = 0
        absolute_wrong = 0
        cartoon_wrong = 0
        giveaway_items = []
        surface_risk = []
        pair_similarity = []
        weak_final_pair = []
        option_length_cv = []
        plausible_distractor_counts = Counter()
        low_surface_plausibility = []
        longest_cue_items = []
        shortest_cue_items = []
        stem_overlap_cue_items = []
        cartoonish_items = []
        for q in qs:
            texts = [norm(o.get("text")) for o in q.get("options", [])]
            duplicate_options += len(texts) - len(set(texts))
            correct_lengths = [len(o.get("text", "").split()) for o in q["options"] if o.get("correct")]
            wrong_lengths = [len(o.get("text", "").split()) for o in q["options"] if not o.get("correct")]
            if correct_lengths and wrong_lengths:
                ratios.append(statistics.mean(correct_lengths) / max(1, statistics.mean(wrong_lengths)))
            raw_lengths = [max(1, len(content_tokens(o.get("text", "")))) for o in q.get("options", [])]
            if raw_lengths and statistics.mean(raw_lengths):
                option_length_cv.append(statistics.pstdev(raw_lengths) / statistics.mean(raw_lengths))

            if isinstance(q.get("correct"), str):
                correct = next(o for o in q["options"] if o.get("correct"))
                wrong = [o for o in q["options"] if not o.get("correct")]
                lengths = {
                    o["letter"]: max(1, len(content_tokens(o.get("text", ""))))
                    for o in q["options"]
                }
                c_len = lengths[correct["letter"]]
                if c_len == max(lengths.values()) and list(lengths.values()).count(c_len) == 1:
                    unique_longest += 1
                    longest_cue_items.append(q.get("id"))
                if c_len == min(lengths.values()) and list(lengths.values()).count(c_len) == 1:
                    unique_shortest += 1
                    shortest_cue_items.append(q.get("id"))

                stem = set(content_tokens(
                    (q.get("situation") or "") + " " + (q.get("question") or "")
                ))
                overlaps = {
                    o["letter"]: len(stem & set(content_tokens(o.get("text", ""))))
                    / max(1, len(set(content_tokens(o.get("text", "")))))
                    for o in q["options"]
                }
                c_overlap = overlaps[correct["letter"]]
                if c_overlap == max(overlaps.values()) and list(overlaps.values()).count(c_overlap) == 1:
                    stem_overlap_top += 1
                    stem_overlap_cue_items.append(q.get("id"))

                correct_tokens = set(content_tokens(correct.get("text", "")))
                wrong_pair_scores = []
                for option in wrong:
                    wrong_tokens = set(content_tokens(option.get("text", "")))
                    score = len(correct_tokens & wrong_tokens) / max(1, len(correct_tokens | wrong_tokens))
                    wrong_pair_scores.append(score)
                nearest_wrong = max(wrong_pair_scores, default=0.0)
                pair_similarity.append(nearest_wrong)
                if nearest_wrong < 0.10:
                    weak_final_pair.append({
                        "id": q.get("id"),
                        "task_id": q.get("task_id"),
                        "nearest_wrong_jaccard": round(nearest_wrong, 3),
                    })

                c_abs = bool(absolute_re.search(correct.get("text", "")))
                w_abs = sum(bool(absolute_re.search(o.get("text", ""))) for o in wrong)
                w_cartoon = sum(bool(cartoon_re.search(o.get("text", ""))) for o in wrong)
                absolute_correct += c_abs
                absolute_wrong += w_abs
                cartoon_wrong += w_cartoon
                if w_cartoon:
                    cartoonish_items.append(q.get("id"))

                wrong_mean_len = statistics.mean(lengths[o["letter"]] for o in wrong)
                risk = (
                    (2.0 if c_overlap == max(overlaps.values()) and list(overlaps.values()).count(c_overlap) == 1 else 0.0)
                    + (1.5 if c_len == max(lengths.values()) and list(lengths.values()).count(c_len) == 1 else 0.0)
                    + 0.8 * w_abs
                    + 0.7 * w_cartoon
                    + max(0.0, c_len / max(1.0, wrong_mean_len) - 1.0) * 2.0
                )
                surface_risk.append({
                    "id": q.get("id"),
                    "task_id": q.get("task_id"),
                    "score": round(risk, 3),
                })

                plausible_count = 0
                plausible_details = []
                for option in wrong:
                    ratio = lengths[option["letter"]] / max(1, c_len)
                    overlap = overlaps[option["letter"]]
                    categorical = bool(absolute_re.search(option.get("text", "")))
                    cartoon = bool(cartoon_re.search(option.get("text", "")))
                    plausible = (
                        0.55 <= ratio <= 1.80
                        and not cartoon
                        and (overlap >= 0.03 or not categorical)
                    )
                    plausible_count += plausible
                    plausible_details.append({
                        "letter": option["letter"],
                        "length_ratio_to_correct": round(ratio, 2),
                        "stem_overlap": round(overlap, 3),
                        "categorical": categorical,
                        "cartoonish": cartoon,
                        "surface_plausible": bool(plausible),
                    })
                plausible_distractor_counts[plausible_count] += 1
                if plausible_count < 2:
                    low_surface_plausibility.append({
                        "id": q.get("id"),
                        "task_id": q.get("task_id"),
                        "plausible_wrong_options": plausible_count,
                        "details": plausible_details,
                    })

            if giveaway_re.search(" ".join(o.get("text", "") for o in q.get("options", []))):
                giveaway_items.append(q.get("id"))

        if max_dev > 0.25:
            findings.append(f"{name}: correct-answer position imbalance is high ({dict(letters)}).")
            status = "FAIL"
        if len(multis) >= 15 and mr_rate_spread > 0.30:
            findings.append(
                f"{name}: multiple-response correct-letter inclusion is imbalanced "
                f"(rate spread={mr_rate_spread:.1%}; internal ceiling 30%)."
            )
            status = "FAIL"
        if len(multis) >= 15 and mr_max_key_share > 0.30:
            findings.append(
                f"{name}: one multiple-response answer-position set is too dominant "
                f"({mr_max_key_share:.1%}; internal ceiling 30%)."
            )
            status = "FAIL"
        med = statistics.median(ratios) if ratios else 1
        if med > 1.35 or med < 0.74:
            findings.append(f"{name}: answer-length cue detected; median correct/wrong ratio={med:.2f}.")
            status = "FAIL"
        if duplicate_options:
            findings.append(f"{name}: {duplicate_options} duplicate option text(s) within items.")
            status = "FAIL"

        longest_rate = unique_longest / n if n else 0
        shortest_rate = unique_shortest / n if n else 0
        overlap_rate = stem_overlap_top / n if n else 0
        correct_absolute_rate = absolute_correct / n if n else 0
        wrong_absolute_rate = absolute_wrong / max(1, 3 * n)
        cartoon_wrong_rate = cartoon_wrong / max(1, 3 * n)
        absolute_gap = wrong_absolute_rate - correct_absolute_rate
        weak_pair_rate = len(weak_final_pair) / n if n else 0
        plausible_ge2_rate = (
            sum(count for num, count in plausible_distractor_counts.items() if num >= 2) / n
            if n else 0
        )
        pair_median = statistics.median(pair_similarity) if pair_similarity else 0
        length_cv_median = statistics.median(option_length_cv) if option_length_cv else 0
        length_cv_p90 = (
            sorted(option_length_cv)[min(len(option_length_cv) - 1, int(len(option_length_cv) * 0.90))]
            if option_length_cv else 0
        )
        surface_risk.sort(key=lambda item: (-item["score"], item["id"] or ""))
        weak_final_pair.sort(key=lambda item: (item["nearest_wrong_jaccard"], item["id"] or ""))

        # These are answer-leak gates, not prose-style preferences. They detect
        # corpus-level shortcuts a candidate could exploit without knowing the
        # architecture: "pick the longest", "pick the option that echoes the
        # stem", or "discard the categorical distractors".
        if longest_rate > 0.24 or shortest_rate > 0.24:
            findings.append(
                f"{name}: local answer-length cue is too strong "
                f"(unique-longest={longest_rate:.1%}, unique-shortest={shortest_rate:.1%})."
            )
            status = "FAIL"
        if overlap_rate > 0.35:
            findings.append(
                f"{name}: correct option too often has the highest lexical overlap with the stem "
                f"({overlap_rate:.1%})."
            )
            status = "FAIL"
        if absolute_gap > 0.12:
            findings.append(
                f"{name}: categorical wording is disproportionately concentrated in distractors "
                f"(wrong={wrong_absolute_rate:.1%}, correct={correct_absolute_rate:.1%})."
            )
            status = "FAIL"
        if cartoon_wrong_rate > 0.09:
            findings.append(
                f"{name}: cartoonish distractor wording is too common "
                f"({cartoon_wrong_rate:.1%}; internal ceiling 9%)."
            )
            status = "FAIL"
        if weak_pair_rate > 0.28:
            findings.append(
                f"{name}: too many single-answer items lack a lexically comparable final distractor "
                f"({weak_pair_rate:.1%} below 0.10 correct-to-nearest-wrong Jaccard)."
            )
            status = "FAIL"
        if plausible_ge2_rate < 0.995:
            findings.append(
                f"{name}: only {plausible_ge2_rate:.1%} of single-answer items have at least "
                "two surface-plausible distractors (internal floor 99.5%)."
            )
            status = "FAIL"
        if giveaway_items:
            findings.append(
                f"{name}: explicit giveaway phrasing appears in {len(giveaway_items)} item(s): "
                + ", ".join(giveaway_items[:12])
            )
            status = "FAIL"

        metrics[name.lower()] = {
            "single_answer_positions": dict(letters),
            "max_position_deviation": round(max_dev, 3),
            "multiple_response_items": len(multis),
            "multiple_response_select_sizes": dict(sorted(mr_select_sizes.items())),
            "multiple_response_correct_letter_counts": dict(mr_correct),
            "multiple_response_letter_opportunities": dict(mr_opportunities),
            "multiple_response_correct_letter_rates": {
                k: round(v, 3) for k, v in mr_letter_rates.items()
            },
            "multiple_response_letter_rate_spread": round(mr_rate_spread, 3),
            "multiple_response_max_key_set_share": round(mr_max_key_share, 3),
            "multiple_response_key_sets": dict(mr_key_sets),
            "multiple_response_position_spread_ceiling": 0.30,
            "multiple_response_key_set_share_ceiling": 0.30,
            "median_correct_wrong_length_ratio": round(med, 3),
            "duplicate_options": duplicate_options,
            "correct_unique_longest_rate": round(longest_rate, 3),
            "correct_unique_shortest_rate": round(shortest_rate, 3),
            "longest_cue_items": longest_cue_items[:60],
            "shortest_cue_items": shortest_cue_items[:60],
            "answer_position_length_cue_ceiling": 0.24,
            "correct_highest_stem_overlap_rate": round(overlap_rate, 3),
            "stem_overlap_cue_items": stem_overlap_cue_items[:80],
            "stem_overlap_cue_ceiling": 0.35,
            "categorical_correct_rate": round(correct_absolute_rate, 3),
            "categorical_wrong_rate": round(wrong_absolute_rate, 3),
            "categorical_wrong_minus_correct": round(absolute_gap, 3),
            "categorical_gap_ceiling": 0.12,
            "cartoonish_wrong_rate": round(cartoon_wrong_rate, 3),
            "cartoonish_items": cartoonish_items[:80],
            "cartoonish_wrong_rate_ceiling": 0.09,
            "nearest_wrong_jaccard_median": round(pair_median, 3),
            "weak_final_pair_rate_lt_0_10": round(weak_pair_rate, 3),
            "weak_final_pair_rate_ceiling": 0.28,
            "weak_final_pair_items": weak_final_pair[:30],
            "surface_plausible_distractor_distribution": dict(sorted(plausible_distractor_counts.items())),
            "surface_plausible_ge_2_rate": round(plausible_ge2_rate, 3),
            "surface_plausibility_internal_floor": 0.995,
            "low_surface_plausibility_items": low_surface_plausibility[:40],
            "option_length_cv_median": round(length_cv_median, 3),
            "option_length_cv_p90": round(length_cv_p90, 3),
            "surface_risk_top": surface_risk[:20],
            "explicit_giveaway_items": giveaway_items[:20],
        }

    # Held-out readiness must be independent *and* high quality. Training-only
    # anti-slop checks are insufficient because weak readiness forms can produce
    # misleading readiness evidence even when the training bank is clean.
    heldout_specs = {
        "foundation": (
            load_json(ROOT / "ccaf" / "data" / "imported_en.json")
            + load_json(ROOT / "ccaf" / "data" / "multi_en.json"),
            load_json(ROOT / "ccaf" / "data" / "readiness_ids.json"),
        ),
        "professional": (
            load_json(ROOT / "ccap" / "data" / "questions.json"),
            load_json(ROOT / "ccap" / "data" / "readiness_ids.json"),
        ),
    }

    def heldout_form_quality(qs):
        singles = [q for q in qs if isinstance(q.get("correct"), str)]
        n = len(singles)
        longest = shortest = overlap_top = 0
        categorical_correct = categorical_wrong = cartoon_wrong = 0
        weak_pair = 0
        plausible_ge2 = 0
        weak_pair_items = []
        low_surface_items = []
        cartoon_items = []
        overlap_items = []
        length_items = []
        for q in singles:
            correct = next(o for o in q.get("options", []) if o.get("correct"))
            wrong = [o for o in q.get("options", []) if not o.get("correct")]
            lengths = {
                o["letter"]: max(1, len(content_tokens(o.get("text", ""))))
                for o in q.get("options", [])
            }
            c_len = lengths[correct["letter"]]
            is_long = c_len == max(lengths.values()) and list(lengths.values()).count(c_len) == 1
            is_short = c_len == min(lengths.values()) and list(lengths.values()).count(c_len) == 1
            longest += is_long
            shortest += is_short
            if is_long or is_short:
                length_items.append(q.get("id"))

            stem = set(content_tokens(
                (q.get("situation") or "") + " " + (q.get("question") or "")
            ))
            overlaps = {
                o["letter"]: len(stem & set(content_tokens(o.get("text", ""))))
                / max(1, len(set(content_tokens(o.get("text", "")))))
                for o in q.get("options", [])
            }
            c_overlap = overlaps[correct["letter"]]
            is_overlap_top = (
                c_overlap == max(overlaps.values())
                and list(overlaps.values()).count(c_overlap) == 1
            )
            overlap_top += is_overlap_top
            if is_overlap_top:
                overlap_items.append(q.get("id"))

            categorical_correct += bool(absolute_re.search(correct.get("text", "")))
            categorical_wrong += sum(
                bool(absolute_re.search(o.get("text", ""))) for o in wrong
            )
            wrong_cartoon_count = sum(
                bool(cartoon_re.search(o.get("text", ""))) for o in wrong
            )
            cartoon_wrong += wrong_cartoon_count
            if wrong_cartoon_count:
                cartoon_items.append(q.get("id"))

            correct_tokens = set(content_tokens(correct.get("text", "")))
            wrong_scores = []
            plausible_count = 0
            for option in wrong:
                wrong_tokens = set(content_tokens(option.get("text", "")))
                score = len(correct_tokens & wrong_tokens) / max(
                    1, len(correct_tokens | wrong_tokens)
                )
                wrong_scores.append(score)
                ratio = len(wrong_tokens) / max(1, len(correct_tokens))
                if not cartoon_re.search(option.get("text", "")) and 0.45 <= ratio <= 2.0:
                    plausible_count += 1
            nearest = max(wrong_scores, default=0)
            if nearest < 0.10:
                weak_pair += 1
                weak_pair_items.append({
                    "id": q.get("id"),
                    "nearest_wrong_jaccard": round(nearest, 3),
                })
            if plausible_count >= 2:
                plausible_ge2 += 1
            else:
                low_surface_items.append({
                    "id": q.get("id"),
                    "plausible_wrong_options": plausible_count,
                })

        wrong_den = max(1, 3 * n)
        categorical_gap = (
            categorical_wrong / wrong_den
            - categorical_correct / max(1, n)
        )
        return {
            "single_answer_items": n,
            "correct_unique_longest_rate": round(longest / max(1, n), 3),
            "correct_unique_shortest_rate": round(shortest / max(1, n), 3),
            "correct_highest_stem_overlap_rate": round(overlap_top / max(1, n), 3),
            "categorical_wrong_minus_correct": round(categorical_gap, 3),
            "cartoonish_wrong_rate": round(cartoon_wrong / wrong_den, 3),
            "weak_final_pair_rate_lt_0_10": round(weak_pair / max(1, n), 3),
            "surface_plausible_ge_2_rate": round(plausible_ge2 / max(1, n), 3),
            "weak_final_pair_items": weak_pair_items[:30],
            "low_surface_plausibility_items": low_surface_items[:30],
            "cartoonish_items": cartoon_items[:30],
            "stem_overlap_cue_items": overlap_items[:30],
            "length_cue_items": length_items[:30],
        }

    heldout_quality_limits = {
        "length_cue_ceiling": 0.27,
        "stem_overlap_ceiling": 0.39,
        "categorical_gap_ceiling": 0.13,
        "cartoonish_wrong_ceiling": 0.12,
        "weak_final_pair_ceiling": 0.32,
        "surface_plausible_floor": 0.95,
    }
    for key, (all_questions, ready) in heldout_specs.items():
        by_id = {q.get("id"): q for q in all_questions}
        form_metrics = {}
        for form_name, form in ready.get("forms", {}).items():
            form_questions = [by_id[qid] for qid in form.get("ids", []) if qid in by_id]
            qmetrics = heldout_form_quality(form_questions)
            form_metrics[form_name] = qmetrics
            if (
                qmetrics["correct_unique_longest_rate"] > heldout_quality_limits["length_cue_ceiling"]
                or qmetrics["correct_unique_shortest_rate"] > heldout_quality_limits["length_cue_ceiling"]
            ):
                findings.append(
                    f"{key.title()} readiness {form_name.upper()}: answer-length cue exceeds "
                    f"{heldout_quality_limits['length_cue_ceiling']:.0%}."
                )
                status = "FAIL"
            if qmetrics["correct_highest_stem_overlap_rate"] > heldout_quality_limits["stem_overlap_ceiling"]:
                findings.append(
                    f"{key.title()} readiness {form_name.upper()}: stem-overlap answer cue is "
                    f"{qmetrics['correct_highest_stem_overlap_rate']:.1%}; ceiling "
                    f"{heldout_quality_limits['stem_overlap_ceiling']:.0%}."
                )
                status = "FAIL"
            if qmetrics["categorical_wrong_minus_correct"] > heldout_quality_limits["categorical_gap_ceiling"]:
                findings.append(
                    f"{key.title()} readiness {form_name.upper()}: categorical wording gap is "
                    f"{qmetrics['categorical_wrong_minus_correct']:.1%}; ceiling "
                    f"{heldout_quality_limits['categorical_gap_ceiling']:.0%}."
                )
                status = "FAIL"
            if qmetrics["cartoonish_wrong_rate"] > heldout_quality_limits["cartoonish_wrong_ceiling"]:
                findings.append(
                    f"{key.title()} readiness {form_name.upper()}: cartoonish distractor rate is "
                    f"{qmetrics['cartoonish_wrong_rate']:.1%}; ceiling "
                    f"{heldout_quality_limits['cartoonish_wrong_ceiling']:.0%}."
                )
                status = "FAIL"
            if qmetrics["weak_final_pair_rate_lt_0_10"] > heldout_quality_limits["weak_final_pair_ceiling"]:
                findings.append(
                    f"{key.title()} readiness {form_name.upper()}: weak-final-pair rate is "
                    f"{qmetrics['weak_final_pair_rate_lt_0_10']:.1%}; ceiling "
                    f"{heldout_quality_limits['weak_final_pair_ceiling']:.0%}."
                )
                status = "FAIL"
            if qmetrics["surface_plausible_ge_2_rate"] < heldout_quality_limits["surface_plausible_floor"]:
                findings.append(
                    f"{key.title()} readiness {form_name.upper()}: only "
                    f"{qmetrics['surface_plausible_ge_2_rate']:.1%} have >=2 surface-plausible "
                    f"distractors; floor {heldout_quality_limits['surface_plausible_floor']:.0%}."
                )
                status = "FAIL"
        metrics[key]["heldout_form_quality"] = form_metrics
        metrics[key]["heldout_quality_limits"] = heldout_quality_limits

    readiness_specs = {
        "foundation": (
            load_json(ROOT / "ccaf" / "data" / "imported_en.json")
            + load_json(ROOT / "ccaf" / "data" / "multi_en.json"),
            load_json(ROOT / "ccaf" / "data" / "readiness_ids.json"),
        ),
        "professional": (
            load_json(ROOT / "ccap" / "data" / "questions.json"),
            load_json(ROOT / "ccap" / "data" / "readiness_ids.json"),
        ),
    }
    for key, (all_questions, ready) in readiness_specs.items():
        held = set(ready.get("ids", []))
        multis = [
            q for q in all_questions
            if q.get("id") in held and isinstance(q.get("correct"), list)
        ]
        opp, corr, keysets = Counter(), Counter(), Counter()
        for q in multis:
            keysets["".join(q.get("correct", []))] += 1
            for option in q.get("options", []):
                letter = option.get("letter")
                opp[letter] += 1
                if option.get("correct"):
                    corr[letter] += 1
        rates = {letter: corr[letter] / max(1, opp[letter]) for letter in sorted(opp)}
        spread = max(rates.values()) - min(rates.values()) if rates else 0
        max_key_share = max(keysets.values()) / len(multis) if multis and keysets else 0
        if len(multis) >= 9 and spread > 0.35:
            findings.append(
                f"{key.title()} held-out MR correct-letter inclusion is imbalanced "
                f"(rate spread={spread:.1%}; internal ceiling 35%)."
            )
            status = "FAIL"
        metrics[key]["heldout_multiple_response_position_metrics"] = {
            "items": len(multis),
            "correct_letter_counts": dict(corr),
            "letter_opportunities": dict(opp),
            "correct_letter_rates": {k: round(v, 3) for k, v in rates.items()},
            "letter_rate_spread": round(spread, 3),
            "key_sets": dict(keysets),
            "max_key_set_share": round(max_key_share, 3),
            "position_spread_ceiling": 0.35,
        }

    return result("06-distractor-quality", status,
                  "Anti-slop and distractor gate across training and held-out readiness: answer cues, option-shape balance, and final-pair plausibility.",
                  findings, metrics)

def validator_07_explanation_quality():
    findings = []
    status = "PASS"
    metrics = {}
    causal_re = re.compile(
        r"\b(because|but|however|while|instead|rather|does not|doesn't|fails?|"
        r"leaves?|adds?|removes?|violates?|requires?|cannot|can't|risk|boundary|"
        r"constraint|depends?|insufficient|unnecessary|premature|after|before)\b",
        re.I,
    )
    slop_re = re.compile(
        r"\b(this is the recommended|this directly addresses|this is the best|"
        r"recommended and reliable|is the most appropriate)\b",
        re.I,
    )
    stop = {
        "the", "a", "an", "and", "or", "to", "of", "in", "for", "is", "are",
        "with", "that", "this", "which", "what", "how", "should", "would",
        "could", "as", "by", "from", "on", "at", "be", "it", "its", "their",
        "your", "using", "use", "into", "when", "where", "who", "why",
    }

    def tokens(text):
        return {
            t for t in re.findall(r"[a-z0-9_]+", (text or "").lower())
            if len(t) > 2 and t not in stop
        }

    for name, qs in (("Foundation", foundation_bank()), ("Professional", professional_bank())):
        empty, short = [], []
        wrong_total = 0
        wrong_causal = 0
        weak_rationale = []
        slop_hits = []
        grounded_scores = []
        for q in qs:
            stem_tokens = tokens((q.get("situation") or "") + " " + (q.get("question") or ""))
            for o in q.get("options", []):
                exp = (o.get("explanation") or "").strip()
                ref = f"{q.get('id')}:{o.get('letter')}"
                if not exp:
                    empty.append(ref)
                    continue
                if len(exp.split()) < 8:
                    short.append(ref)
                exp_tokens = tokens(exp)
                grounding = len(stem_tokens & exp_tokens) / max(1, len(stem_tokens | exp_tokens))
                grounded_scores.append(grounding)
                if slop_re.search(exp):
                    slop_hits.append(ref)
                if not o.get("correct"):
                    wrong_total += 1
                    has_reason = bool(causal_re.search(exp))
                    wrong_causal += has_reason
                    if not has_reason and grounding < 0.05:
                        weak_rationale.append(ref)

        causal_rate = wrong_causal / wrong_total if wrong_total else 0
        grounding_median = statistics.median(grounded_scores) if grounded_scores else 0
        low_grounding_rate = (
            sum(score < 0.05 for score in grounded_scores) / len(grounded_scores)
            if grounded_scores else 0
        )
        if empty:
            findings.append(f"{name}: {len(empty)} options have no rationale ({len(set(x.split(':')[0] for x in empty))} questions affected).")
            status = "FAIL"
        if short:
            findings.append(f"{name}: {len(short)} option rationales are shorter than 8 words.")
            status = "FAIL"
        if causal_rate < 0.73:
            findings.append(
                f"{name}: only {causal_rate:.1%} of wrong-option rationales contain an explicit "
                "causal/contrast reason (internal floor 73%)."
            )
            status = "FAIL"
        if slop_hits:
            findings.append(
                f"{name}: AI-template rationale phrasing appears in {len(slop_hits)} option(s): "
                + ", ".join(slop_hits[:20])
            )
            status = "FAIL"

        metrics[name.lower()] = {
            "empty_explanations": len(empty),
            "short_explanations": len(short),
            "wrong_rationale_causal_rate": round(causal_rate, 3),
            "wrong_rationale_causal_floor": 0.74,
            "explanation_stem_grounding_median": round(grounding_median, 3),
            "low_grounding_rate_lt_0_05": round(low_grounding_rate, 3),
            "weak_rationale_items": weak_rationale[:40],
            "ai_template_phrase_hits": slop_hits[:40],
            "sample_empty": empty[:12],
            "sample_short": short[:12],
        }

    # Readiness explanations are part of the evidence loop: after a held-out
    # attempt, the learner must receive a defensible reason for every rejected
    # option, not a lower-quality explanation layer than the training bank.
    heldout_specs = {
        "foundation": (
            load_json(ROOT / "ccaf" / "data" / "imported_en.json")
            + load_json(ROOT / "ccaf" / "data" / "multi_en.json"),
            load_json(ROOT / "ccaf" / "data" / "readiness_ids.json"),
        ),
        "professional": (
            load_json(ROOT / "ccap" / "data" / "questions.json"),
            load_json(ROOT / "ccap" / "data" / "readiness_ids.json"),
        ),
    }
    heldout_causal_floor = 0.70
    for track, (all_questions, readiness) in heldout_specs.items():
        by_id = {q.get("id"): q for q in all_questions}
        form_metrics = {}
        for form_name, form in readiness.get("forms", {}).items():
            empty = []
            short = []
            slop_hits = []
            weak_wrong = []
            wrong_total = 0
            wrong_causal = 0
            grounded_scores = []
            for qid in form.get("ids", []):
                q = by_id.get(qid)
                if not q:
                    continue
                stem_tokens = tokens(
                    (q.get("situation") or "") + " " + (q.get("question") or "")
                )
                for option in q.get("options", []):
                    exp = (option.get("explanation") or "").strip()
                    ref = f"{qid}:{option.get('letter')}"
                    if not exp:
                        empty.append(ref)
                        continue
                    if len(exp.split()) < 8:
                        short.append(ref)
                    exp_tokens = tokens(exp)
                    grounding = len(stem_tokens & exp_tokens) / max(
                        1, len(stem_tokens | exp_tokens)
                    )
                    grounded_scores.append(grounding)
                    if slop_re.search(exp):
                        slop_hits.append(ref)
                    if not option.get("correct"):
                        wrong_total += 1
                        has_reason = bool(causal_re.search(exp))
                        wrong_causal += has_reason
                        if not has_reason:
                            weak_wrong.append(ref)

            causal_rate = wrong_causal / max(1, wrong_total)
            grounding_median = (
                statistics.median(grounded_scores) if grounded_scores else 0
            )
            form_metrics[form_name] = {
                "wrong_options": wrong_total,
                "wrong_rationale_causal_rate": round(causal_rate, 3),
                "wrong_rationale_causal_floor": heldout_causal_floor,
                "empty_explanations": len(empty),
                "short_explanations": len(short),
                "ai_template_phrase_hits": slop_hits[:40],
                "weak_wrong_rationale_items": weak_wrong[:60],
                "explanation_stem_grounding_median": round(grounding_median, 3),
            }
            label = f"{track.title()} readiness {form_name.upper()}"
            if empty:
                findings.append(
                    f"{label}: {len(empty)} option rationale(s) are empty."
                )
                status = "FAIL"
            if short:
                findings.append(
                    f"{label}: {len(short)} option rationale(s) are shorter than 8 words."
                )
                status = "FAIL"
            if causal_rate < heldout_causal_floor:
                findings.append(
                    f"{label}: wrong-option rationale causal rate is {causal_rate:.1%}; "
                    f"internal floor is {heldout_causal_floor:.0%}."
                )
                status = "FAIL"
            if slop_hits:
                findings.append(
                    f"{label}: stock answer-explaining phrasing appears in "
                    f"{len(slop_hits)} rationale(s): " + ", ".join(slop_hits[:12])
                )
                status = "FAIL"

        metrics[track]["heldout_form_rationale_quality"] = form_metrics

    return result("07-explanation-quality", status,
                  "Rationales in training and held-out readiness must be complete, causal for rejected options, scenario-grounded, and free of stock answer-explaining slop.",
                  findings, metrics)


def validator_08_scenario_and_skill_transfer():
    findings = []
    status = "PASS"
    metrics = {}
    decision_re = re.compile(
        r"\b(which|what|how|choose|select|design|most effective|best|should|primary|root cause|trade-?off)\b",
        re.I,
    )
    operator_patterns = {
        "first_next": r"\b(first|next|initial|immediate|before anything|first action|next step)\b",
        "before_after": r"\b(before|after|prior to|following)\b",
        "root_cause": r"\b(root cause|most likely cause|diagnos|investigate first|failure layer)\b",
        "best_most": r"\b(best|most effective|most appropriate|strongest|safest|most robust|best fit)\b",
        "minimum_change": r"\b(minimum|minimal|least change|most directly|directly fixes|simplest)\b",
        "tradeoff": r"\b(trade-?off|balance|cost|latency|quality|risk|constraint)\b",
    }
    for name, qs in (("Foundation", foundation_bank()), ("Professional", professional_bank())):
        scenario = sum(bool((q.get("situation") or "").strip()) for q in qs)
        decision = sum(bool(decision_re.search(q.get("question", ""))) for q in qs)
        scenario_pct = scenario / len(qs) * 100 if qs else 0
        decision_pct = decision / len(qs) * 100 if qs else 0
        if scenario_pct < 85:
            findings.append(f"{name}: scenario-rich item share is only {scenario_pct:.1f}%.")
            status = "FAIL"
        if decision_pct < 75:
            findings.append(f"{name}: decision/judgment stem share is only {decision_pct:.1f}%.")
            status = "FAIL"
        operator_counts = Counter()
        for q in qs:
            text = (q.get("situation") or "") + " " + (q.get("question") or "")
            for label, pattern in operator_patterns.items():
                if re.search(pattern, text, re.I):
                    operator_counts[label] += 1

        # Internal curriculum floors; these are training-method targets, not
        # assertions about the real exam's percentage distribution.
        operator_floors = {"first_next": 20, "root_cause": 8, "minimum_change": 8}
        for label, floor in operator_floors.items():
            if operator_counts[label] < floor:
                findings.append(
                    f"{name}: {label} operator coverage is only {operator_counts[label]} "
                    f"items; internal curriculum floor is {floor}."
                )
                status = "FAIL"
        metrics[name.lower()] = {
            "scenario_pct": round(scenario_pct, 1),
            "decision_stem_pct": round(decision_pct, 1),
            "operator_counts": dict(operator_counts),
            "operator_floors": operator_floors,
            "operator_categories_present": sum(bool(operator_counts[k]) for k in operator_patterns),
        }

    # Readiness forms must exercise the decision protocol itself, not merely
    # sample task statements. These floors are curriculum requirements, not
    # claims about the real exam's operator distribution.
    heldout_operator_specs = {
        "foundation": (
            load_json(ROOT / "ccaf" / "data" / "imported_en.json")
            + load_json(ROOT / "ccaf" / "data" / "multi_en.json"),
            load_json(ROOT / "ccaf" / "data" / "readiness_ids.json"),
        ),
        "professional": (
            load_json(ROOT / "ccap" / "data" / "questions.json"),
            load_json(ROOT / "ccap" / "data" / "readiness_ids.json"),
        ),
    }
    heldout_operator_floors = {
        "first_next": 4,
        "before_after": 8,
        "root_or_minimum": 3,
        "categories_present": 4,
    }
    for track, (all_questions, readiness) in heldout_operator_specs.items():
        by_id = {q.get("id"): q for q in all_questions}
        forms = {}
        for form_name, form in readiness.get("forms", {}).items():
            counts = Counter()
            for qid in form.get("ids", []):
                q = by_id.get(qid)
                if not q:
                    continue
                text = (q.get("situation") or "") + " " + (q.get("question") or "")
                for label, pattern in operator_patterns.items():
                    if re.search(pattern, text, re.I):
                        counts[label] += 1
            categories = sum(bool(counts[label]) for label in operator_patterns)
            root_or_minimum = counts["root_cause"] + counts["minimum_change"]
            forms[form_name] = {
                "operator_counts": dict(counts),
                "operator_categories_present": categories,
                "root_or_minimum_count": root_or_minimum,
                "floors": heldout_operator_floors,
            }
            label = f"{track.title()} readiness {form_name.upper()}"
            if counts["first_next"] < heldout_operator_floors["first_next"]:
                findings.append(
                    f"{label}: FIRST/NEXT operator coverage is {counts['first_next']}; "
                    f"internal floor is {heldout_operator_floors['first_next']}."
                )
                status = "FAIL"
            if counts["before_after"] < heldout_operator_floors["before_after"]:
                findings.append(
                    f"{label}: before/after operator coverage is {counts['before_after']}; "
                    f"internal floor is {heldout_operator_floors['before_after']}."
                )
                status = "FAIL"
            if root_or_minimum < heldout_operator_floors["root_or_minimum"]:
                findings.append(
                    f"{label}: root-cause/minimum-change coverage is {root_or_minimum}; "
                    f"internal floor is {heldout_operator_floors['root_or_minimum']}."
                )
                status = "FAIL"
            if categories < heldout_operator_floors["categories_present"]:
                findings.append(
                    f"{label}: only {categories} operator families are represented; "
                    f"internal floor is {heldout_operator_floors['categories_present']}."
                )
                status = "FAIL"
        metrics[track]["heldout_operator_coverage"] = forms

    source = (ROOT / "scripts" / "build-pages.mjs").read_text(encoding="utf-8")
    lab_markers = ["Multi-Tool Agent", "Claude Code", "Structured Data Extraction", "Multi-Agent Research"]
    missing = [m for m in lab_markers if m not in source]
    if missing:
        findings.append("Foundation path does not expose all four official hands-on exercise families: " + ", ".join(missing))
        status = "FAIL"
    metrics["hands_on_lab_markers_present"] = len(lab_markers) - len(missing)

    scenario_path = ROOT / "ccaf" / "data" / "scenario_cases.json"
    official_scenarios = [
        "Customer Support Resolution Agent",
        "Code Generation with Claude Code",
        "Multi-Agent Research System",
        "Developer Productivity with Claude",
        "Claude Code for Continuous Integration",
        "Structured Data Extraction",
    ]
    scenario_count = prompt_count = 0
    if not scenario_path.exists():
        findings.append("Foundation scenario-transfer corpus is missing.")
        status = "FAIL"
    else:
        scenario_data = load_json(scenario_path)
        scenarios = scenario_data.get("scenarios", [])
        scenario_count = len(scenarios)
        prompt_count = sum(len(s.get("prompts", [])) for s in scenarios)
        names = [s.get("name") for s in scenarios]
        if names != official_scenarios:
            findings.append("Foundation scenario-transfer corpus does not match the six published scenario families.")
            status = "FAIL"
        if prompt_count < 18:
            findings.append(f"Foundation scenario-transfer corpus has only {prompt_count} open tasks; expected at least 18.")
            status = "FAIL"

    capstone_path = ROOT / "ccap" / "data" / "capstone.json"
    artifact_count = stress_count = 0
    if not capstone_path.exists():
        findings.append("Professional end-to-end capstone is missing.")
        status = "FAIL"
    else:
        capstone = load_json(capstone_path)
        artifact_count = len(capstone.get("artifacts", []))
        stress_count = len(capstone.get("stress_tests", []))
        if artifact_count < 9 or stress_count < 5:
            findings.append(
                f"Professional capstone is too shallow: {artifact_count} artifacts / {stress_count} stress tests."
            )
            status = "FAIL"

    metrics["foundation_scenario_families"] = scenario_count
    metrics["foundation_open_case_tasks"] = prompt_count
    metrics["professional_capstone_artifacts"] = artifact_count
    metrics["professional_capstone_stress_tests"] = stress_count
    return result("08-skill-transfer", status,
                  "Scenario judgment, decision-operator coverage in training/readiness, official Foundation case transfer, hands-on labs, and Professional end-to-end architecture transfer.",
                  findings, metrics)


def _token_set(q):
    txt = " ".join([q.get("situation") or "", q.get("question") or ""])
    toks = re.findall(r"[a-z0-9_]+", txt.lower())
    stop = {"the","a","an","and","or","to","of","in","for","is","are","with","that","this","which","what","how","your"}
    return {t for t in toks if len(t) > 2 and t not in stop}


def validator_09_duplication_and_balance():
    findings = []
    status = "PASS"
    metrics = {}
    split_specs = {
        "Foundation": (
            load_json(ROOT / "ccaf" / "data" / "imported_en.json")
            + load_json(ROOT / "ccaf" / "data" / "multi_en.json"),
            load_json(ROOT / "ccaf" / "data" / "readiness_ids.json"),
        ),
        "Professional": (
            load_json(ROOT / "ccap" / "data" / "questions.json"),
            load_json(ROOT / "ccap" / "data" / "readiness_ids.json"),
        ),
    }
    for name, qs in (("Foundation", foundation_bank()), ("Professional", professional_bank())):
        exact = Counter(norm((q.get("situation") or "") + " " + q.get("question", "")) for q in qs)
        exact_dupes = [k for k, v in exact.items() if k and v > 1]
        if exact_dupes:
            findings.append(f"{name}: {len(exact_dupes)} exact duplicate stems.")
            status = "FAIL"

        by_obj = defaultdict(list)
        for q in qs:
            by_obj[(q.get("domain"), q.get("objective"))].append(q)
        near = []
        for group in by_obj.values():
            sets = [(_token_set(q), q.get("id")) for q in group]
            for i in range(len(sets)):
                a, aid = sets[i]
                for j in range(i + 1, len(sets)):
                    b, bid = sets[j]
                    if not a or not b:
                        continue
                    jac = len(a & b) / len(a | b)
                    if jac >= 0.78:
                        near.append((aid, bid, round(jac, 2)))
                        if len(near) >= 40:
                            break
                if len(near) >= 40:
                    break
            if len(near) >= 40:
                break

        # Held-out must be independent by content as well as by item ID.
        all_questions, readiness = split_specs[name]
        held_ids = set(readiness.get("ids", []))
        train_questions = [q for q in all_questions if q.get("id") not in held_ids]
        held_questions = [q for q in all_questions if q.get("id") in held_ids]
        train_by_task = defaultdict(list)
        for q in train_questions:
            train_by_task[str(q.get("task_id"))].append((_token_set(q), q.get("id")))
        leakage = []
        max_leakage = 0.0
        max_leakage_pair = None
        for h in held_questions:
            hs = _token_set(h)
            best_score, best_id = 0.0, None
            for ts, tid in train_by_task.get(str(h.get("task_id")), []):
                if not hs or not ts:
                    continue
                score = len(hs & ts) / len(hs | ts)
                if score > best_score:
                    best_score, best_id = score, tid
            if best_score > max_leakage:
                max_leakage = best_score
                max_leakage_pair = (h.get("id"), best_id, round(best_score, 3))
            if best_score >= 0.25:
                leakage.append((h.get("id"), best_id, round(best_score, 3)))
        if leakage:
            findings.append(
                f"{name}: {len(leakage)} held-out item(s) are too similar to training "
                "within the same official task (Jaccard >= 0.25)."
            )
            status = "FAIL"

        form_sets = {
            form_name: set(form.get("ids", []))
            for form_name, form in readiness.get("forms", {}).items()
        }
        form_overlap = []
        names = sorted(form_sets)
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                overlap = sorted(form_sets[names[i]] & form_sets[names[j]])
                if overlap:
                    form_overlap.append((names[i], names[j], overlap))
        if form_overlap:
            findings.append(f"{name}: readiness forms overlap by item ID.")
            status = "FAIL"

        counts = Counter((q.get("domain"), q.get("objective")) for q in qs)
        vals = [v for k, v in counts.items() if k[1]]
        ratio = max(vals) / min(vals) if vals else math.inf
        if ratio > 3.0:
            findings.append(f"{name}: objective coverage imbalance max/min={ratio:.2f}.")
            status = "FAIL"
        if len(near) > max(10, len(qs) * 0.03):
            findings.append(f"{name}: high near-duplicate pressure ({len(near)} sampled pairs).")
            status = "FAIL"
        metrics[name.lower()] = {
            "exact_duplicate_stems": len(exact_dupes),
            "near_duplicate_pairs_sampled": len(near),
            "near_duplicate_examples": near[:10],
            "objective_count_min": min(vals) if vals else 0,
            "objective_count_median": statistics.median(vals) if vals else 0,
            "objective_count_max": max(vals) if vals else 0,
            "objective_max_min_ratio": round(ratio, 2) if vals else None,
            "heldout_items": len(held_questions),
            "heldout_training_max_jaccard_same_task": round(max_leakage, 3),
            "heldout_training_max_pair": max_leakage_pair,
            "heldout_training_jaccard_ceiling": 0.25,
            "heldout_pairs_at_or_above_0_25": len(leakage),
            "heldout_leakage_examples": leakage[:10],
            "readiness_form_id_overlap_pairs": len(form_overlap),
        }
    return result("09-duplication-balance", status,
                  "Checks repetition, objective balance, and semantic/ID leakage between training and held-out readiness.",
                  findings, metrics)


def validator_10_learning_methodology():
    src = (ROOT / "scripts" / "build-pages.mjs").read_text(encoding="utf-8")
    app = (ROOT / "docs" / "app.js").read_text(encoding="utf-8")
    engine = (ROOT / "utils" / "build_exam_html.py").read_text(encoding="utf-8")
    foundation_exam_shell = (ROOT / "ccaf" / "dist" / "exam_en.html").read_text(encoding="utf-8")
    professional_exam_shell = (ROOT / "ccap" / "dist" / "exam_en.html").read_text(encoding="utf-8")
    findings = []
    status = "PASS"

    signal_path = ROOT / "validation" / "architect" / "external_evidence.md"
    if not signal_path.exists():
        findings.append("External Architect readiness-evidence review is missing.")
        status = "FAIL"
    else:
        signal_text = signal_path.read_text(encoding="utf-8")
        required_signal_markers = [
            "Source hierarchy",
            "Candidate signals",
            "several options can sound reasonable",
            "Difficulty reports conflict",
            "candidate/community material out of answer-key authority",
            "current-doc review for product-sensitive claims",
        ]
        missing_signal_markers = [m for m in required_signal_markers if m not in signal_text]
        if missing_signal_markers:
            findings.append(
                "External readiness-evidence review is incomplete: " + ", ".join(missing_signal_markers)
            )
            status = "FAIL"

    # Foundation method must remain practice-first and ordered.
    dashboard_start = src.index("function trainingDashboard")
    dashboard_end = src.index("const REPORT_THEME_READINGS", dashboard_start)
    dashboard = src[dashboard_start:dashboard_end]
    ordered_markers = [
        "Diagnostic", "Study", "Retrieval", "Scenario transfer", "Hands-on",
        "Spaced review", "Full mock", "Held-out readiness", "Evidence",
    ]
    positions = [dashboard.find(x) for x in ordered_markers]
    if any(x < 0 for x in positions) or positions != sorted(positions):
        findings.append(
            "Foundation sequence is missing or out of order: diagnostic -> study -> retrieval -> "
            "scenario transfer -> hands-on -> spaced review -> full mock -> held-out readiness -> evidence."
        )
        status = "FAIL"

    # Professional must have its own workspace instead of a loose guide/exam link.
    prof_start = src.index("function professionalDashboard")
    prof_end = src.index("function trainingDashboard", prof_start)
    prof_dashboard = src[prof_start:prof_end]
    prof_markers = ["Diagnostic", "Study", "Retrieval", "Capstone", "Spaced review", "Full mock", "Held-out readiness", "Evidence"]
    prof_positions = [prof_dashboard.find(x) for x in prof_markers]
    if any(x < 0 for x in prof_positions) or prof_positions != sorted(prof_positions):
        findings.append("Professional task-first sequence is missing or out of order.")
        status = "FAIL"
    if "38 objectives" not in prof_dashboard or "data-prof-objective-key" not in prof_dashboard:
        findings.append("Professional workspace does not surface mastery across all 38 objectives.")
        status = "FAIL"

    # Study-mode generation effect and full rationale review.
    for marker, message in [
        ("reason_label", "Study mode has no self-explanation step before feedback."),
        ("function commitStudy", "Study mode does not explicitly commit reasoning before grading."),
        ("const showExpl = reveal && Boolean(opt.explanation)", "Study feedback does not expose rationale for every option after commitment."),
        ("noteMastery(q, correct)", "Graded task solutions do not update task-statement mastery."),
        ("FIXED_EXAM", "Held-out readiness cannot enforce exam-only behavior."),
    ]:
        if marker not in engine:
            findings.append(message)
            status = "FAIL"

    if "ccaf-exam-en:mastery" not in app or "ccarp-exam-en:mastery" not in app:
        findings.append("Foundation and Professional mastery are not both persisted/surfaced.")
        status = "FAIL"
    if "ccaf-cases:state" not in app or "ccarp-capstone:state" not in app:
        findings.append("Scenario/capstone transfer evidence is not persisted.")
        status = "FAIL"
    if "professionalReady = checked === 10 && caseDone === 6 && labDone === 4" not in app:
        findings.append("Foundation -> Professional training gate is missing one or more evidence signals.")
        status = "FAIL"

    # Retention and routing invariants. Acquisition mastery stays fast (three
    # distinct correct items), while uncertainty and actual misses are handled
    # by delayed retrieval instead of forcing every correct answer into review.
    full_mock_format = {
        "foundation_full_mock_items": 60 if (
            'const PER_DOMAIN = {"1": 16, "2": 11, "3": 12, "4": 12, "5": 9};'
            in foundation_exam_shell
        ) else None,
        "professional_full_mock_items": 63 if (
            'const PER_DOMAIN = {"1": 11, "2": 8, "3": 12, "4": 10, "5": 9, "6": 9, "7": 4};'
            in professional_exam_shell
        ) else None,
    }
    if full_mock_format["foundation_full_mock_items"] != 60:
        findings.append("Foundation full training mock no longer draws the official-sized 60-question allocation.")
        status = "FAIL"
    if full_mock_format["professional_full_mock_items"] != 63:
        findings.append("Professional full training mock no longer draws the official-sized 63-question blueprint allocation.")
        status = "FAIL"

    critical_launch_checks = {
        "fresh_preset_parsed": 'fresh: params.get("fresh") === "1"' in engine,
        "fresh_preset_bypasses_saved_attempt": "const saved = preset && preset.fresh ? null : load();" in engine,
        "due_review_links_force_fresh_attempt": app.count("?mode=study&focus=misses&fresh=1") >= 4,
        "diagnostic_links_force_fresh_attempt": app.count("?mode=exam&length=quick&focus=all&fresh=1") >= 2,
        "full_mock_links_force_fresh_attempt": app.count("?mode=exam&length=full&focus=all&fresh=1") >= 4,
    }
    missing_launch_checks = [k for k, ok in critical_launch_checks.items() if not ok]
    if missing_launch_checks:
        findings.append(
            "Route-critical attempts can be shadowed by stale saved state: "
            + ", ".join(missing_launch_checks)
        )
        status = "FAIL"

    route_markers = {
        "distinct_item_mastery": "if (!ids.includes(q.id)) ids.push(q.id);",
        "mastery_resets_on_error": "cur.streakIds = [];",
        "spaced_1_3_7_days": "const REVIEW_INTERVALS = [0, REVIEW_DAY, 3 * REVIEW_DAY, 7 * REVIEW_DAY];",
        "low_confidence_correct_review": 'else if (confidence === "low")',
        "uncertain_due_retrieval": "item.uncertain === true",
        "mixed_domain_interleaving": 'if (state.focus === "all" || state.focus === "report")',
    }
    missing_route_markers = [
        label for label, marker in route_markers.items() if marker not in engine
    ]
    if missing_route_markers:
        findings.append(
            "Retention/interleaving methodology is missing: "
            + ", ".join(missing_route_markers)
        )
        status = "FAIL"

    # Baseline diagnostic is routing evidence, not learning evidence. It must
    # remain isolated from mastery and weak-spot scheduling, while preserving
    # enough task/domain detail to choose the first targeted remediation unit.
    diagnostic_route_checks = {
        "dedicated_diagnostic_record": "const DIAGNOSTIC_KEY = STORE_KEY + \":diagnostic\";" in engine,
        "quick_exam_identified_as_baseline": "function isBaselineDiagnostic()" in engine,
        "diagnostic_excluded_from_learning_state": "if (isBaselineDiagnostic()) return;" in engine,
        "diagnostic_task_profile": "tasks: taskStat" in engine and "domains:" in engine,
        "foundation_diagnostic_read": "ccaf-exam-en:diagnostic" in app,
        "professional_diagnostic_read": "ccarp-exam-en:diagnostic" in app,
        "task_level_diagnostic_targeting": "diagnosticWeakTargets" in app and "Diagnostic gap → Task" in app,
        "diagnostic_gap_persists_until_mastery": "diagnosticPendingTarget" in app and "remediation queue until mastery" in app,
        "foundation_blueprint_weighted_coverage": "const domainWeights = [27, 18, 20, 20, 15];" in app,
        "professional_blueprint_weighted_coverage": "const domainWeights = [17, 13, 19, 16, 14, 14, 7];" in app,
        "remaining_blueprint_value_priority": "remainingValue" in app and "b.remainingValue - a.remainingValue" in app,
        "diagnostic_not_mastery_copy": "result only chooses the first study target" in app.lower(),
    }
    missing_diagnostic_route = [
        label for label, present in diagnostic_route_checks.items() if not present
    ]
    if missing_diagnostic_route:
        findings.append(
            "Diagnostic routing/methodology is missing: "
            + ", ".join(missing_diagnostic_route)
        )
        status = "FAIL"

    # Verify runtime navigation order, not only the declarative step copy.
    # A regression can keep all UI labels while moving a branch earlier/later
    # and silently change what the learner is told to do next.
    foundation_runtime_start = app.find("const trainingDashboard = document.querySelector('[data-training-dashboard]')")
    professional_runtime_start = app.find("const professionalDashboard = document.querySelector('[data-prof-training-dashboard]')")
    foundation_runtime = app[foundation_runtime_start:professional_runtime_start] if (
        foundation_runtime_start >= 0 and professional_runtime_start > foundation_runtime_start
    ) else ""
    professional_runtime = app[professional_runtime_start:] if professional_runtime_start >= 0 else ""

    runtime_sequences = {
        "Foundation": (
            foundation_runtime,
            [
                "if (missCount > 0)",
                "} else if (!Object.keys(masteryItems).length && !diagnostic)",
                "} else if (diagnosticPendingTarget)",
                "const mockPriority = Boolean(mockResult && !mockPassed && !mockRemediated && mockWeakTaskRow);",
                "} else if (caseDone < 6)",
                "} else if (labDone < 4)",
                "} else if (retentionPendingCount > 0)",
                "} else if (!mockResult)",
                "} else if (!readinessAResult)",
            ],
        ),
        "Professional": (
            professional_runtime,
            [
                "if (missCount > 0)",
                "} else if (!Object.keys(masteryItems).length && !diagnostic)",
                "} else if (diagnosticPendingTarget)",
                "const mockPriority = Boolean(mockResult && !mockPassed && !mockRemediated && mockWeakTaskRow);",
                "} else if (capstoneEvidenced < 14)",
                "} else if (retentionPendingCount > 0)",
                "} else if (!mockResult)",
                "} else if (!readinessAResult)",
            ],
        ),
    }
    runtime_route_order = {}
    for label, (block, markers) in runtime_sequences.items():
        marker_positions = [block.find(marker) for marker in markers]
        ok = bool(block) and all(pos >= 0 for pos in marker_positions) and marker_positions == sorted(marker_positions)
        runtime_route_order[label.lower()] = {
            "ok": ok,
            "positions": marker_positions,
        }
        if not ok:
            findings.append(f"{label} runtime learner-route branches are missing or out of order.")
            status = "FAIL"

    # Learner-facing remediation should be narrow enough to study immediately.
    # Full domain defaults remain in the ontology, but the dashboard exposes only
    # task-specific primary reasoning. Four rules/traps is the hard cognitive-load
    # ceiling for one remediation unit.
    route_ontology = json.loads(
        (ROOT / "validation" / "architect" / "knowledge_ontology.json").read_text()
    )
    primary_rule_counts = []
    primary_trap_counts = []
    route_tracks = route_ontology.get("tracks", {})
    for track_code in ("CCAR-F", "CCAR-P"):
        track = route_tracks.get(track_code, {})
        for domain in track.get("domains", {}).values():
            for task in domain.get("tasks", []):
                reasoning = task.get("reasoning", {})
                primary_rule_counts.append(len(reasoning.get("primary_decision_rule_ids", [])))
                primary_trap_counts.append(len(reasoning.get("primary_trap_family_ids", [])))
    max_primary_rules = max(primary_rule_counts, default=0)
    max_primary_traps = max(primary_trap_counts, default=0)
    if not primary_rule_counts or min(primary_rule_counts, default=0) < 1:
        findings.append("Task-level remediation has an objective with no primary decision rule.")
        status = "FAIL"
    if not primary_trap_counts or min(primary_trap_counts, default=0) < 1:
        findings.append("Task-level remediation has an objective with no primary trap family.")
        status = "FAIL"
    if max_primary_rules > 4 or max_primary_traps > 4:
        findings.append(
            "Task-level remediation is too broad: "
            f"max primary rules={max_primary_rules}, traps={max_primary_traps}; ceiling is 4."
        )
        status = "FAIL"

    # Targeted remediation must operate below the domain level. Each official
    # task exposes its governing rule, decision hinge, failure mode, and traps;
    # the dashboard routes weak objectives directly to that compact Decision Map.
    reasoning_route_checks = {
        "ontology_loaded_in_dashboard": "knowledge_ontology.json" in src,
        "task_reasoning_renderer": "objectiveReasoningDetails" in src,
        "primary_task_reasoning": (
            "primary_decision_rules" in src and "primary_trap_families" in src
        ),
        "decision_hinge_visible": "Decision hinge:" in src,
        "failure_mode_visible": "Failure mode:" in src,
        "task_anchors": (
            "data-task-id" in src
            and "task-foundation-" in src
            and "task-professional-" in src
        ),
        "task_level_remediation": "taskRowForDomain" in app and "Decision Map" in app,
        "targeted_reasoning_reveal": "revealTargetedReasoning" in app,
    }
    missing_reasoning_route = [
        label for label, present in reasoning_route_checks.items() if not present
    ]
    if missing_reasoning_route:
        findings.append(
            "Task-level Decision Map/remediation is missing: "
            + ", ".join(missing_reasoning_route)
        )
        status = "FAIL"

    # A failed held-out form must trigger new training evidence before another
    # unseen form is consumed. This protects the independence/value of forms.
    if (
        "remediationAfterFailure" not in app
        or "!readinessPassed && latestFailedReadiness && !remediationAfterFailure" not in app
    ):
        findings.append("Foundation held-out failure does not enforce remediation before the next unseen form.")
        status = "FAIL"
    if (
        "!readinessAResult.passed && !readinessBResult && !remediationAfterFailure" not in app
        or "Remediation is evidenced by new training work" not in app
    ):
        findings.append("Professional held-out failure does not enforce remediation before Form B.")
        status = "FAIL"

    # A course cannot claim readiness while a scheduled weak/uncertain retrieval
    # is already due. Future reviews do not block the fast path; due reviews do.
    if (
        "masteredCount === 30 && mockPassed && readinessPassed && missCount === 0 && retentionPendingCount === 0"
        not in app
    ):
        findings.append("Foundation readiness gate does not require passed full mock, due-review clearance, and delayed evidence for prior weakness.")
        status = "FAIL"
    if (
        "masteredCount === 38 && capstoneEvidenced === 14 && mockPassed" not in app
        or "readinessPassed && evidenceCount === 10 && missCount === 0 && retentionPendingCount === 0" not in app
    ):
        findings.append("Professional readiness gate does not require passed full mock, due-review clearance, and delayed evidence for prior weakness.")
        status = "FAIL"

    retention_markers = {
        "weak_item_state": "const weakItems = Object.values(missItems).filter" in app,
        "delayed_retrieval_gate": "const retentionPendingCount = weakItems.filter" in app,
        "one_delayed_success_required": "(Number(item.streak) || 0) < 2" in app,
        "readiness_form_not_consumed_early": "Delayed retrieval checkpoint" in app,
        "full_mock_result_persisted": 'BASE_STORE_KEY + ":mock-result"' in engine,
        "task_level_exam_results_persisted": engine.count("tasks: taskStat") >= 3,
        "foundation_full_mock_read": "ccaf-exam-en:mock-result" in app,
        "professional_full_mock_read": "ccarp-exam-en:mock-result" in app,
        "full_mock_pass_before_heldout": "Full mock · 60" in app and "Full mock · 63" in app,
        "failed_mock_requires_new_study": app.count("!mockPassed && !mockRemediated") >= 2,
        "mock_remediation_scoped_to_failed_objective": app.count("mockWeakObjectiveKey") >= 2 and app.count("mockTaskItem.mastered") >= 2,
        "failed_mock_objective_preempts_general_coverage": app.count("const mockPriority = Boolean(mockResult && !mockPassed && !mockRemediated && mockWeakTaskRow);") >= 2 and app.count("const coverage = mockPriority") >= 2,
        "heldout_remediation_scoped_to_failed_objective": app.count("readinessWeakObjectiveKey") >= 2 and app.count("readinessTaskItem.mastered") >= 2,
        "domain_fallback_for_legacy_results": app.count("mockWeakDomain") >= 2 and app.count("readinessWeakDomain") >= 2,
        "failed_mock_requires_retry": app.count("else if (!mockPassed)") >= 2,
    }
    missing_retention_markers = [
        label for label, present in retention_markers.items() if not present
    ]
    if missing_retention_markers:
        findings.append(
            "Delayed-retention readiness methodology is missing: "
            + ", ".join(missing_retention_markers)
        )
        status = "FAIL"

    # Held-out sets: no overlap with training, official-sized forms, objective coverage.
    fmeta_path = ROOT / "ccaf" / "data" / "readiness_ids.json"
    pmeta_path = ROOT / "ccap" / "data" / "readiness_ids.json"
    readiness_metrics = {}
    if not fmeta_path.exists() or not pmeta_path.exists():
        findings.append("Held-out readiness metadata is missing.")
        status = "FAIL"
    else:
        fmeta = load_json(fmeta_path)
        pmeta = load_json(pmeta_path)
        fforms = fmeta.get("forms", {})
        pforms = pmeta.get("forms", {})
        if list(fforms) != ["a", "b", "c"]:
            findings.append("Foundation must keep three independent held-out forms A/B/C.")
            status = "FAIL"
        if list(pforms) != ["a", "b"]:
            findings.append("Professional must keep two independent held-out forms A/B.")
            status = "FAIL"

        fsets = [set(fforms[k].get("ids", [])) for k in fforms]
        if any(len(s) != 60 for s in fsets):
            findings.append("Every Foundation held-out form must contain exactly 60 items.")
            status = "FAIL"
        for i in range(len(fsets)):
            for j in range(i + 1, len(fsets)):
                if fsets[i] & fsets[j]:
                    findings.append("Foundation held-out forms overlap.")
                    status = "FAIL"
        if any(len(fforms[k].get("per_objective", {})) != 30 for k in fforms):
            findings.append("Each Foundation held-out form must cover all 30 task statements.")
            status = "FAIL"
        if any(int(fforms[k].get("multiple_response", 0)) < 1 for k in fforms):
            findings.append("Each Foundation held-out form must include multiple-response.")
            status = "FAIL"

        psets = [set(pforms[k].get("ids", [])) for k in pforms]
        if any(len(s) != 63 for s in psets):
            findings.append("Every Professional held-out form must contain exactly 63 items.")
            status = "FAIL"
        if len(psets) == 2 and psets[0] & psets[1]:
            findings.append("Professional held-out forms overlap.")
            status = "FAIL"
        if any(len(pforms[k].get("per_objective", {})) != 38 for k in pforms):
            findings.append("Each Professional held-out form must cover all 38 objectives.")
            status = "FAIL"
        if any(int(pforms[k].get("multiple_response", 0)) < 1 for k in pforms):
            findings.append("Each Professional held-out form must include multiple-response.")
            status = "FAIL"
        if int(pmeta.get("training_min_per_objective", 0)) < 5:
            findings.append("Professional held-out split leaves fewer than five training items for an objective.")
            status = "FAIL"
        f_training_ids = {q["id"] for q in foundation_bank()}
        p_training_ids = {q["id"] for q in professional_bank()}
        if f_training_ids & set(fmeta.get("ids", [])):
            findings.append("Foundation held-out items leak into the ordinary training bank.")
            status = "FAIL"
        if p_training_ids & set(pmeta.get("ids", [])):
            findings.append("Professional held-out items leak into the ordinary training bank.")
            status = "FAIL"

        readiness_metrics = {
            "foundation_forms": {k: {
                "items": v.get("items"),
                "multiple_response": v.get("multiple_response"),
                "objectives": len(v.get("per_objective", {})),
            } for k, v in fforms.items()},
            "foundation_training_remaining": len(f_training_ids),
            "professional_forms": {
                k: {
                    "items": v.get("items"),
                    "multiple_response": v.get("multiple_response"),
                    "objectives": len(v.get("per_objective", {})),
                } for k, v in pforms.items()
            },
            "professional_training_remaining": len(p_training_ids),
            "professional_training_min_per_objective": pmeta.get("training_min_per_objective"),
        }

    # Core public UI stays training-focused.
    marketing_terms = [
        "book the slot", "Partner Academy", "tier discount", "OnVUE system test",
        "Workspace ready", "Independent study interface", "not affiliated",
    ]
    hits = [t for t in marketing_terms if t.lower() in src.lower()]
    if hits:
        findings.append("Training UX still contains non-training copy: " + ", ".join(hits))
        status = "FAIL"

    return result(
        "10-learning-methodology",
        status,
        "Checks the learner route: diagnostic targeting, acquisition mastery, spaced retention, interleaving, transfer evidence, remediation-gated held-out readiness, and training-only UX.",
        findings,
        {
            "foundation_sequence": ordered_markers,
            "professional_sequence": prof_markers,
            "readiness": readiness_metrics,
            "runtime_route_order": runtime_route_order,
            "full_mock_format": full_mock_format,
            "critical_launch_checks": critical_launch_checks,
            "retention_route": {
                "objective_mastery_distinct_items": 3,
                "baseline_diagnostic_counts_toward_mastery": False,
                "baseline_diagnostic_creates_weak_spot_debt": False,
                "baseline_diagnostic_routes_at_task_level": True,
                "diagnostic_weak_tasks_persist_until_mastery": True,
                "coverage_prioritized_by_remaining_blueprint_value": True,
                "foundation_domain_weights": [27, 18, 20, 20, 15],
                "professional_domain_weights": [17, 13, 19, 16, 14, 14, 7],
                "weak_spot_review_intervals_days": [1, 3, 7],
                "low_confidence_correct_schedules_review": True,
                "high_confidence_wrong_prioritized": "confidencePriority(m[b].confidence)" in engine,
                "mixed_attempts_interleaved_across_domains": True,
                "failed_readiness_requires_remediation_before_next_form": True,
                "due_reviews_block_readiness_claim": True,
                "prior_weak_answers_require_one_delayed_retrieval": True,
                "full_1_3_7_cycle_does_not_block_fast_path": True,
                "passed_full_mock_required_before_heldout": True,
                "failed_full_mock_requires_remediation_then_retry": True,
                "mock_and_heldout_results_include_task_scores": True,
                "mock_remediation_scoped_to_weakest_objective": True,
                "failed_mock_objective_preempts_general_coverage": True,
                "heldout_remediation_scoped_to_weakest_objective": True,
                "legacy_results_fall_back_to_weakest_domain": True,
                "task_level_decision_map": True,
                "targeted_remediation_uses_rule_hinge_failure_mode": True,
                "weakest_domain_routes_to_specific_task": True,
                "primary_reasoning_only_in_task_remediation": True,
                "max_primary_rules_per_task": max_primary_rules,
                "max_primary_traps_per_task": max_primary_traps,
                "primary_reasoning_cognitive_load_ceiling": 4,
            },
            "non_training_hits": hits,
        },
    )


VALIDATORS = [
    validator_01_official_blueprint,
    validator_02_provenance_and_scope,
    validator_03_exam_format_fidelity,
    validator_04_objective_coverage,
    validator_05_key_integrity_and_defensibility,
    validator_06_distractor_quality,
    validator_07_explanation_quality,
    validator_08_scenario_and_skill_transfer,
    validator_09_duplication_and_balance,
    validator_10_learning_methodology,
]


def write_report(r):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    stem = r["validator"]
    (REPORT_DIR / f"{stem}.json").write_text(
        json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    lines = [
        f"# {stem}", "", f"**Status:** {r['status']}", "", r["summary"], "",
        "## Findings", "",
    ]
    lines += [f"- {x}" for x in r["findings"]] if r["findings"] else ["- None."]
    lines += ["", "## Metrics", "", "~~~json",
              json.dumps(r["metrics"], indent=2, ensure_ascii=False), "~~~", ""]
    (REPORT_DIR / f"{stem}.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", type=int, choices=range(1, 11))
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()
    funcs = [VALIDATORS[args.only - 1]] if args.only else VALIDATORS
    results = []
    for fn in funcs:
        r = fn()
        results.append(r)
        if not args.no_write:
            write_report(r)
        print(f"{r['status']:4}  {r['validator']}: {r['summary']}")
        for f in r["findings"][:8]:
            print(f"      - {f}")
        if len(r["findings"]) > 8:
            print(f"      - ... {len(r['findings']) - 8} more")
    if len(results) > 1 and not args.no_write:
        aggregate = {
            "validators": len(results),
            "pass": sum(r["status"] == "PASS" for r in results),
            "warn": sum(r["status"] == "WARN" for r in results),
            "fail": sum(r["status"] == "FAIL" for r in results),
            "results": [{"validator": r["validator"], "status": r["status"]} for r in results],
        }
        (REPORT_DIR / "summary.json").write_text(json.dumps(aggregate, indent=2) + "\n", encoding="utf-8")
    return 1 if any(r["status"] == "FAIL" for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())

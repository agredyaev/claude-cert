#!/usr/bin/env python3
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


TAXONOMY = load("validation/architect/decision_taxonomy.json")

# Training-evidence mappings. These are methodology links, not official
# blueprint claims: they connect reusable reasoning rules to the end-to-end
# Professional evidence artifacts that exercise those rules.
CAPSTONE_BY_RULE = {
    "R01": ["problem-frame", "adr", "stakeholder"],
    "R02": ["problem-frame", "adr"],
    "R03": ["integration", "governance"],
    "R04": ["operations", "evaluation"],
    "R05": ["integration", "governance"],
    "R06": ["adr", "integration"],
    "R07": ["integration", "handoff"],
    "R08": ["evaluation", "handoff"],
    "R09": ["integration", "handoff"],
    "R10": ["governance", "stakeholder"],
    "R11": ["evaluation"],
    "R12": ["cost-latency", "evaluation"],
    "R13": ["adr", "cost-latency"],
    "R14": ["operations"],
    "R15": ["problem-frame", "handoff"],
    "R16": ["integration", "handoff"],
    "R17": ["operations", "handoff"],
    "R18": ["adr", "stakeholder", "handoff"],
}

STRESS_BY_RULE = {
    "R03": ["overprivileged-tool", "irreversible-request"],
    "R04": ["stale-retrieval", "cost-latency-drift"],
    "R05": ["overprivileged-tool"],
    "R07": ["stale-retrieval"],
    "R08": ["slice-regression"],
    "R10": ["irreversible-request"],
    "R11": ["slice-regression"],
    "R12": ["cost-latency-drift"],
    "R14": ["stale-retrieval", "cost-latency-drift"],
    "R17": ["stale-retrieval"],
}


def ordered_unique(values):
    return list(dict.fromkeys(values))


def reasoning_for(track, domain, task_id):
    mapping = TAXONOMY["mappings"][track]
    default = mapping["domain_defaults"].get(str(domain), {})
    override = mapping.get("task_overrides", {}).get(str(task_id), {})
    rules = ordered_unique(default.get("rules", []) + override.get("rules", []))
    traps = ordered_unique(default.get("traps", []) + override.get("traps", []))
    # Task overrides are the learner-facing primary remediation layer. Domain
    # defaults remain in the full reasoning graph as background context.
    primary_rules = ordered_unique(override.get("rules", []))
    primary_traps = ordered_unique(override.get("traps", []))
    rule_details = [
        {
            "id": rid,
            "name": TAXONOMY["decision_rules"][rid]["name"],
            "rule": TAXONOMY["decision_rules"][rid]["rule"],
            "decision_hinge": TAXONOMY["decision_rules"][rid]["discriminator"],
            "failure_mode": TAXONOMY["decision_rules"][rid]["failure_mode"],
        }
        for rid in rules
    ]
    trap_details = [
        {
            "id": tid,
            "name": TAXONOMY["trap_families"][tid]["name"],
            "tell": TAXONOMY["trap_families"][tid]["tell"],
        }
        for tid in traps
    ]
    primary_rule_details = [item for item in rule_details if item["id"] in primary_rules]
    primary_trap_details = [item for item in trap_details if item["id"] in primary_traps]
    return {
        "decision_rule_ids": rules,
        "trap_family_ids": traps,
        "decision_rules": rule_details,
        "trap_families": trap_details,
        "decision_hinges": [item["decision_hinge"] for item in rule_details],
        "failure_modes": [item["failure_mode"] for item in rule_details],
        "trap_tells": [item["tell"] for item in trap_details],
        "primary_decision_rule_ids": primary_rules,
        "primary_trap_family_ids": primary_traps,
        "primary_decision_rules": primary_rule_details,
        "primary_trap_families": primary_trap_details,
        "primary_decision_hinges": [item["decision_hinge"] for item in primary_rule_details],
        "primary_failure_modes": [item["failure_mode"] for item in primary_rule_details],
        "primary_trap_tells": [item["tell"] for item in primary_trap_details],
    }


def foundation():
    bp = load("ccaf/data/blueprint.json")
    meta = load("ccaf/data/objectives.json")
    guidance = load("ccaf/data/objective_guidance.json")
    source_matrix = load("validation/architect/source_matrix.json")
    cases = load("ccaf/data/scenario_cases.json")["scenarios"]
    questions = load("ccaf/data/imported_en.json") + load("ccaf/data/multi_en.json")
    readiness = load("ccaf/data/readiness_ids.json")
    held = set(readiness.get("ids", []))

    q_by_task = defaultdict(list)
    for q in questions:
        q_by_task[str(q["task_id"])].append(q)

    report_by_task = defaultdict(list)
    for rid, tid in meta["objective_subdomains"].items():
        report_by_task[str(tid)].append(rid)

    case_by_domain = defaultdict(list)
    for case in cases:
        for d in case["primary_domains"]:
            case_by_domain[str(d)].append(case["id"])

    out = {"code": "CCAR-F", "domains": {}}
    for d, spec in bp["domains"].items():
        tasks = []
        for i, statement in enumerate(spec["objectives"], 1):
            tid = f"{d}.{i}"
            qs = q_by_task[tid]
            report_ids = sorted(report_by_task.get(tid, []))
            tasks.append({
                "id": tid,
                "statement": statement,
                "score_report_units": [
                    {
                        "id": rid,
                        "statement": meta["objectives"][rid],
                        "explanation": guidance[rid]["explanation"],
                        "example": guidance[rid]["example"],
                        "guidance": guidance[rid]["guidance"],
                    }
                    for rid in report_ids
                ],
                "reasoning": reasoning_for("CCAR-F", d, tid),
                "case_families": case_by_domain.get(d, []),
                "transfer_evidence": {
                    "scenario_family_ids": case_by_domain.get(d, []),
                    "held_out_item_count": sum(q["id"] in held for q in qs),
                },
                "sources": source_matrix["foundation"]["domains"][d]["sources"],
                "questions": {
                    "total": len(qs),
                    "training": sum(q["id"] not in held for q in qs),
                    "held_out": sum(q["id"] in held for q in qs),
                    "multiple_response": sum(
                        isinstance(q.get("correct"), list) for q in qs
                    ),
                },
            })
        out["domains"][d] = {
            "name": spec["name"],
            "weight": spec["weight"],
            "tasks": tasks,
        }

    out["scenario_families"] = [
        {
            "id": c["id"],
            "name": c["name"],
            "primary_domains": c["primary_domains"],
            "prompt_count": len(c["prompts"]),
        }
        for c in cases
    ]
    return out


def professional():
    bp = load("ccap/data/objectives.json")
    guidance = load("ccap/data/objective_guidance.json")
    source_matrix = load("validation/architect/source_matrix.json")
    questions = load("ccap/data/questions.json")
    readiness = load("ccap/data/readiness_ids.json")
    held = set(readiness.get("ids", []))

    q_by_task = defaultdict(list)
    for q in questions:
        q_by_task[str(q["task_id"])].append(q)

    capstone = load("ccap/data/capstone.json")
    out = {"code": "CCAR-P", "domains": {}}
    for d, spec in bp["domains"].items():
        tasks = []
        for i, statement in enumerate(spec["objectives"], 1):
            tid = f"{d}.{i}"
            qs = q_by_task[tid]
            g = guidance[tid]
            reasoning = reasoning_for("CCAR-P", d, tid)
            rules = reasoning["decision_rule_ids"]
            capstone_ids = ordered_unique([
                artifact
                for rid in rules
                for artifact in CAPSTONE_BY_RULE.get(rid, [])
            ])
            stress_ids = ordered_unique([
                stress
                for rid in rules
                for stress in STRESS_BY_RULE.get(rid, [])
            ])
            tasks.append({
                "id": tid,
                "statement": statement,
                "explanation": g["explanation"],
                "example": g["example"],
                "guidance": g["guidance"],
                "reasoning": reasoning,
                "transfer_evidence": {
                    "capstone_artifact_ids": capstone_ids,
                    "stress_test_ids": stress_ids,
                    "held_out_item_count": sum(q["id"] in held for q in qs),
                },
                "sources": source_matrix["professional"]["domains"][d]["sources"],
                "questions": {
                    "total": len(qs),
                    "training": sum(q["id"] not in held for q in qs),
                    "held_out": sum(q["id"] in held for q in qs),
                    "multiple_response": sum(
                        isinstance(q.get("correct"), list) for q in qs
                    ),
                },
            })
        out["domains"][d] = {
            "name": spec["name"],
            "weight": spec["weight"],
            "tasks": tasks,
        }

    out["capstone"] = {
        "artifact_count": len(capstone.get("artifacts", [])),
        "stress_test_count": len(capstone.get("stress_tests", [])),
        "artifacts": [
            {"id": a["id"], "title": a["title"]}
            for a in capstone.get("artifacts", [])
        ],
        "stress_tests": [
            {"id": a["id"], "title": a["title"]}
            for a in capstone.get("stress_tests", [])
        ],
    }
    return out


def reasoning_coverage(tracks):
    coverage = {}
    for code, track in tracks.items():
        tasks = [
            task
            for domain in track["domains"].values()
            for task in domain["tasks"]
        ]
        coverage[code] = {
            "tasks": len(tasks),
            "tasks_with_decision_rules": sum(
                bool(t["reasoning"]["decision_rule_ids"]) for t in tasks
            ),
            "tasks_with_trap_families": sum(
                bool(t["reasoning"]["trap_family_ids"]) for t in tasks
            ),
            "decision_rules_used": sorted({
                rid
                for t in tasks
                for rid in t["reasoning"]["decision_rule_ids"]
            }),
            "trap_families_used": sorted({
                tid
                for t in tasks
                for tid in t["reasoning"]["trap_family_ids"]
            }),
        }
    return coverage


def main():
    tracks = {
        "CCAR-F": foundation(),
        "CCAR-P": professional(),
    }
    data = {
        "version": 3,
        "purpose": (
            "Canonical learning graph: official scope -> finer guidance -> "
            "decision rules -> decision hinges / failure modes -> trap families -> "
            "transfer evidence -> questions -> held-out evidence -> primary sources."
        ),
        "reasoning_taxonomy": {
            "purpose": TAXONOMY["purpose"],
            "decision_rules": TAXONOMY["decision_rules"],
            "trap_families": TAXONOMY["trap_families"],
        },
        "reasoning_coverage": reasoning_coverage(tracks),
        "tracks": tracks,
    }
    path = ROOT / "validation/architect/knowledge_ontology.json"
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(path)


if __name__ == "__main__":
    main()

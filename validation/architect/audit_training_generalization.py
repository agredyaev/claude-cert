#!/usr/bin/env python3
"""Independent grouped and option-only surface diagnostics for both tracks.

Fit only on ordinary training material. Leave an entire objective out while
predicting training examples in that objective, rather than evaluating on the
same items used to estimate feature statistics. Compare to the existing held-out
sets, and remove scenario/question/objective text for a stronger ablation.
"""
import json
import statistics
from pathlib import Path

import validate_redteam as redteam

ROOT = Path(__file__).resolve().parents[2]


def expected_hit(q, score):
    scores = [score(q, o) for o in q["options"]]
    tied = [i for i, x in enumerate(scores) if abs(x - max(scores)) < 1e-10]
    return sum(q["options"][i]["letter"] in redteam.keyset(q) for i in tied) / len(tied)


def main():
    report = {
        "purpose": "diagnostic cross-objective and option-only checks; not official scoring",
        "tracks": {},
    }
    for name, data in redteam.TRACKS.items():
        training = [q for q in data["train"] if isinstance(q["correct"], str)]
        held_out = [q for form in data["forms"].values() for q in form if isinstance(q["correct"], str)]
        fit, _ = redteam.train_surface_attack(data["train"])
        fold_scores = []
        per_objective = {}
        for task in sorted({q["task_id"] for q in training}):
            other = [q for q in training if q["task_id"] != task]
            fold = [q for q in training if q["task_id"] == task]
            scorer, _ = redteam.train_surface_attack(other)
            hits = [expected_hit(q, scorer) for q in fold]
            fold_scores += hits
            per_objective[task] = {"n": len(fold), "accuracy": round(statistics.mean(hits), 4)}
        option_only = lambda q, o: fit(dict(q, situation="", question="", objective=""), o)
        chance = statistics.mean(1 / len(q["options"]) for q in held_out)
        report["tracks"][name] = {
            "training_single_count": len(training),
            "heldout_single_count": len(held_out),
            "training_leave_objective_out_accuracy": round(statistics.mean(fold_scores), 4),
            "training_leave_objective_out_by_task": per_objective,
            "heldout_surface_accuracy": round(statistics.mean(expected_hit(q, fit) for q in held_out), 4),
            "heldout_options_only_accuracy": round(statistics.mean(expected_hit(q, option_only) for q in held_out), 4),
            "chance": chance,
        }
    out = ROOT / "validation/architect/training-generalization-audit.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    for name, data in report["tracks"].items():
        print(name, json.dumps({k:v for k,v in data.items() if k != "training_leave_objective_out_by_task"}))


if __name__ == "__main__":
    main()

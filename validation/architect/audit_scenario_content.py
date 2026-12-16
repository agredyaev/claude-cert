#!/usr/bin/env python3
"""Diagnostic content audit for the separate Foundation scenario simulator.

The 70 core validators do not cover scenario_exam.json. These measurements
extend their analysis without altering any release thresholds. A tie contributes
fractional expected success, so fixed source order cannot favor an attacker.
"""
import collections
import itertools
import json
import statistics
from pathlib import Path

import validate_redteam as redteam

ROOT = Path(__file__).resolve().parents[2]


def rows_for(data):
    rows = []
    for case in data["cases"]:
        for question in case["items"]:
            q = dict(question, situation=case["brief"], case=case["id"])
            q["options"] = [
                dict(o, letter=chr(65 + i))
                for i, o in enumerate(question["options"])
            ]
            key = [o["letter"] for o in q["options"] if o["correct"]]
            q["correct"] = key if len(key) > 1 else key[0]
            rows.append(q)
    return rows


def attack(rows, scorer):
    hits = []
    for q in rows:
        scores = [scorer(q, o) for o in q["options"]]
        peak = max(scores)
        tied = [i for i, value in enumerate(scores) if abs(value - peak) < 1e-10]
        hits.append(sum(q["options"][i]["correct"] for i in tied) / len(tied))
    return round(statistics.mean(hits), 4)


def main():
    data = json.loads((ROOT / "ccaf/data/scenario_exam.json").read_text())
    rows = rows_for(data)
    singles = [q for q in rows if q["select"] == 1]
    core = redteam.TRACKS["Foundation"]
    scorer, _ = redteam.train_surface_attack(core["train"])
    option_only = lambda q, o: scorer(dict(q, situation="", question=""), o)
    longest = lambda q, o: len(redteam.tokens(o["text"]))
    shortest = lambda q, o: -len(redteam.tokens(o["text"]))

    # Train on five cases and predict the sixth, not train and test on
    # alternate questions from the same shared scenario.
    held_case = {}
    for case in data["cases"]:
        test = [q for q in singles if q["case"] == case["id"]]
        train = [q for q in singles if q["case"] != case["id"]]
        fitted, _ = redteam.train_surface_attack(train)
        held_case[case["id"]] = {
            "n": len(test),
            "surface": attack(test, fitted),
            "option_only": attack(test, lambda q, o: fitted(dict(q, situation="", question=""), o)),
        }

    all_core = core["train"] + list(itertools.chain.from_iterable(core["forms"].values()))
    similarities = []
    for q in rows:
        terms = set(redteam.tokens(q["question"]))
        similarities.append(max(redteam.jaccard(terms, set(redteam.tokens(k["question"]))) for k in all_core))

    attempts = []
    for combo in itertools.combinations(data["cases"], 4):
        questions = [q for c in combo for q in c["items"]]
        attempts.append({
            "domains": sorted(collections.Counter(q["domain"] for q in questions).items()),
            "mr": sum(q["select"] > 1 for q in questions),
        })

    scores = {
        "trained_on_core_surface": attack(singles, scorer),
        "trained_on_core_options_only": attack(singles, option_only),
        "longest_option": attack(singles, longest),
        "shortest_option": attack(singles, shortest),
        "leave_one_case_out_surface": round(sum(x["surface"] * x["n"] for x in held_case.values()) / len(singles), 4),
        "leave_one_case_out_options_only": round(sum(x["option_only"] * x["n"] for x in held_case.values()) / len(singles), 4),
    }
    chance = statistics.mean(1 / len(q["options"]) for q in singles)
    warnings = [f"{name}: {value:.1%} vs {chance:.1%} chance" for name,value in scores.items() if value - chance > .10]
    brief_floor = sum(len(redteam.tokens(q["explanation"])) < 10 for q in rows)
    if brief_floor:
        warnings.append(f"{brief_floor}/{len(rows)} explanations have fewer than 10 normalized tokens; manual editorial review queue, not proof of invalid keys")

    summary = {
        "purpose": "diagnostic, not live exam score or replacement for core release gates",
        "version": data["version"],
        "cases": len(data["cases"]),
        "questions": len(rows),
        "singles": len(singles),
        "multi_response": len(rows) - len(singles),
        "source_single_key_positions": dict(sorted(collections.Counter(q["correct"] for q in singles).items())),
        "combinations": len(attempts),
        "domain_draw": attempts[0]["domains"],
        "all_combinations_same_domain_draw": all(a["domains"] == attempts[0]["domains"] for a in attempts),
        "min_max_mr_per_attempt": [min(a["mr"] for a in attempts), max(a["mr"] for a in attempts)],
        "random_single_answer_baseline": chance,
        "cue_attacks": scores,
        "leave_one_case_out": held_case,
        "max_question_token_jaccard_against_core": round(max(similarities), 4),
        "question_similarity_at_least_0_58": sum(x >= .58 for x in similarities),
        "explanations_below_10_normalized_tokens": brief_floor,
        "warnings": warnings,
    }
    out = ROOT / "validation/architect/scenario-content-audit.json"
    out.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

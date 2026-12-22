"""Verify worked decisions and available practice against both active blueprints."""
from collections import Counter
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]


def data(name):
    return json.loads((root / name).read_text(encoding="utf-8"))


def check(condition, message):
    if not condition:
        raise ValueError(message)


f = data("ccaf/data/blueprint.json")["domains"]
p = data("ccap/data/blueprint_dec2026.json")["domains"]
foundation = {f"{d}.{i}" for d, row in f.items() for i, _ in enumerate(row["objectives"], 1)}
professional = {f"{row['id']}.{i}" for row in p for i, _ in enumerate(row["skills"], 1)}
fg = (root / "ccaf/guide_en.md").read_text(encoding="utf-8")
pg = (root / "ccap/guide_en.md").read_text(encoding="utf-8").split("## Supplemental reference")[0]
worked = re.findall(r"^## (\d+\.\d+) [^\n]+\n\n\*\*Worked decision\.\*\* .+", fg, re.M)
check(Counter(worked) == Counter(foundation), "Foundation worked decisions differ from blueprint")
sections = re.split(r"^### [^\n]+ · (\d+)%\n", pg, flags=re.M)
check(len(sections) == 1 + 2 * len(p), "Professional domain count")
for i, row in enumerate(p):
    weight, body = sections[1 + 2*i:3 + 2*i]
    check(int(weight) == row["weight"], f"Wrong weight for {row['name']}")
    ids = re.findall(r"^\*\*(\d+\.\d+) [^\n]+?\*\* .+", body, re.M)
    expected = [f"{row['id']}.{n}" for n in range(1, len(row["skills"]) + 1)]
    check(ids == expected, f"Wrong skill order for {row['name']}")

bank = data("ccaf/data/imported_en.json") + data("ccaf/data/multi_en.json")
forms = data("ccaf/data/readiness_ids.json")["forms"]
held = {qid for form in forms.values() for qid in form["ids"]}
study = [q for q in bank if q["id"] not in held]
check(len(held) == 180 and len(study) == 305, "Check Foundation form boundaries")
diagnostic = data("ccap/data/dec2026_diagnostic.json")["items"]
scored = [q for q in data("ccap/data/dec2026_mock_a.json")["items"] if q["scored"]]
check(len(scored) == 60 and len(diagnostic) == 39, "Check December form counts")
for label, items, ids in [
    ("Foundation study", study, foundation),
    ("Professional diagnostic", diagnostic, professional),
    ("Professional scored A", scored, professional),
]:
    counts = Counter(q["task_id"] for q in items)
    check(set(counts) == ids, f"{label} missing {ids - set(counts)} or extra {set(counts) - ids}")
    print(f"{label} | {len(counts)} skills | {len(items)} items | min {min(counts.values())}, max {max(counts.values())}")
    print(" ".join(f"{key}={counts[key]}" for key in sorted(counts)))

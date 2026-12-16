#!/usr/bin/env python3
"""Regression tests for the pinned assessment membership contract."""
from pathlib import Path
import json
import unittest

from build_readiness_sets import preserve_form

ROOT = Path(__file__).resolve().parents[1]


def item(qid, task, correct):
    return {"id": qid, "domain": 1, "task_id": task, "correct": correct}


class ReadinessManifestTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            item("old-a", "1.1", "A"),
            item("old-b", "1.2", ["A", "B"]),
            item("practice-a", "1.1", "C"),
            item("practice-b", "1.2", "D"),
        ]
        self.existing = {"version": 1, "ids": ["old-b", "old-a"]}

    def test_new_questions_do_not_change_membership_or_order(self):
        pool = self.items + [item("new", "1.1", "D")]
        result = preserve_form("test:a", self.existing, pool, {"1": 2})
        self.assertEqual(result["ids"], self.existing["ids"])
        self.assertEqual(result["multiple_response"], 1)
        self.assertEqual(result["per_objective"], {"1.1": 1, "1.2": 1})

    def test_missing_or_previously_reserved_item_fails_closed(self):
        with self.assertRaises(SystemExit):
            preserve_form("test:a", self.existing, self.items[1:], {"1": 2})

    def test_duplicate_membership_rejected(self):
        with self.assertRaises(SystemExit):
            preserve_form("test:a", {"ids": ["old-a", "old-a"]}, self.items, {"1": 2})

    def test_committed_manifest_union_is_ordered_and_disjoint(self):
        for track in ("ccaf", "ccap"):
            manifest = json.loads((ROOT / track / "data/readiness_ids.json").read_text())
            ids = [qid for form in manifest["forms"].values() for qid in form["ids"]]
            self.assertEqual(ids, manifest["ids"])
            self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()

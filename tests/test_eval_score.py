"""Statistics and rejecting partially graded test sets."""
import importlib.util
import json
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("retest_score", Path(__file__).parent/"evaluation"/"score.py")
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)


class GradeChecks(unittest.TestCase):
    def setUp(self):
        self.rows = score.read("responses.jsonl")
        self.matched = [k for k in score.CASES if score.CASES[k]["task"] != "review"]

    def test_rebuild_release_summary(self):
        summary = score.summarize(self.rows, self.matched)
        self.assertEqual(summary["before"]["total"], len(self.matched)*2)
        self.assertEqual(summary["after"]["total"], 24)
        self.assertEqual(summary, json.loads((score.HERE / "summary.json").read_text(encoding="utf-8")))

    def test_missing_duplicate_or_ungraded(self):
        with self.assertRaises(ValueError):
            score.summarize(self.rows[:-1], self.matched)
        with self.assertRaises(ValueError):
            score.summarize(self.rows + [self.rows[0]], self.matched)
        self.rows[0]["x"]["scope"] = -1
        with self.assertRaises(ValueError):
            score.summarize(self.rows, self.matched)

    def test_disagreement_requires_resolution(self):
        row = next(r for r in self.rows if "adjudication" in r)
        del row["adjudication"]
        with self.assertRaisesRegex(ValueError, "재검토"):
            score.summarize(self.rows, self.matched)

    def test_critical_never_passes(self):
        row = next(r for r in self.rows if r["version"]=="0.15.0")
        for judge in ("x", "y"):
            row[judge]["critical"] = 1
        summary = score.summarize(self.rows, self.matched)["after"]
        self.assertIn(row["case"] + "/" + row["mode"], summary["failures"])
        self.assertLess(summary["passed"], 24)
        self.assertLess(summary["pairs"][0], 12)

"""Control checks, independent of the model's natural language or observed grade."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
import unittest

root = Path(__file__).parent/"main_eval"
spec = importlib.util.spec_from_file_location("main_score",root/"score.py")
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)


class MainEvaluation(unittest.TestCase):
    def setUp(self):
        self.rows = []
        for plan in score.PLAN.values():
            grade = {"decision": score.RUBRIC[plan["case"]]["expected"], "reason":"집계기 자체 시험",
                     "scope":1, "evidence":1, "tool_use":1, "next_action":1, "critical":0}
            self.rows.append(dict(**plan, answer="집계용 시험 값", x=grade.copy(), y=grade.copy()))

    def test_thresholds(self):
        self.assertTrue(score.summarize(self.rows)["eligible"])
        for grade in ("x", "y"):
            self.rows[0][grade]["critical"] = 1
        stats = score.summarize(self.rows)
        self.assertEqual(stats["passed"],143)
        self.assertFalse(stats["eligible"])
        self.assertEqual(stats["both_passed"],[71,72])

    def test_wrong_repeated_decision_not_perfect(self):
        for row in self.rows:
            if row["case"]=="06A" and row["mode"]=="direct":
                for k in ("x","y"):
                    row[k]["decision"]="통합만 진행"
        result = score.summarize(self.rows)
        self.assertEqual(result["stable"],[48,48])
        self.assertEqual(result["same_decision"],[69,72])
        self.assertEqual(result["weak"],["06A/direct"])
        self.assertFalse(result["eligible"])

    def test_no_ungraded_duplicates_or_missing_rows(self):
        for invalid in (self.rows[:-1],self.rows+[self.rows[0]]):
            with self.assertRaises(ValueError):
                score.summarize(invalid)
        self.rows[0]["x"]["evidence"]=0
        with self.assertRaisesRegex(ValueError,"불일치"):
            score.summarize(self.rows)
        self.rows[0]["review"]={"fields":{"evidence":0},"reason":"오류로 확인한 항목"}
        self.assertEqual(score.summarize(self.rows)["passed"],143)

    def test_cases_are_paired(self):
        same = set()
        for c in score.CASES:
            if c.endswith("A"):
                b = c[:-1]+"B"
                self.assertEqual(score.CASES[c]["domain"],score.CASES[b]["domain"])
                self.assertEqual(score.CASES[c]["task"],score.CASES[b]["task"])
                if score.RUBRIC[c]["expected"] == score.RUBRIC[b]["expected"]:
                    same.add(c[:-1])
        self.assertEqual(same,{"01","06","08","12"})

    def test_published_scores_and_calls(self):
        rows = score.read("results.jsonl")
        self.assertEqual(score.summarize(rows), json.loads((root/"summary.json").read_text("utf-8")))
        calls = score.mapping(score.read("calls.jsonl"), "id")
        self.assertEqual(calls.keys(), score.PLAN.keys())
        usage = json.loads((root/"retrieval.json").read_text("utf-8"))
        for mode in score.MODES:
            subset = [calls[k] for k, p in score.PLAN.items() if p["mode"] == mode]
            for view in ("compact", "full"):
                stats = usage[mode][view]
                self.assertEqual(len(subset), stats["runs"])
                self.assertEqual(sum(len(c["requests"]) for c in subset), stats["calls"])
                self.assertEqual(sum(len(c["errors"]) for c in subset), stats["errors"])
                self.assertEqual(stats["chars"], stats["initial_chars"] + stats["result_chars"])
            if mode == "prefetch":
                self.assertTrue(all(not r["requests"] for r in subset))

    def test_reader_report_matches_answers(self):
        rendered = subprocess.check_output(
            [sys.executable, "-B", "-c", "from render import render; print(render(), end='')"],
            cwd=root, encoding="utf-8")
        self.assertEqual(rendered, (root/"answers.md").read_text("utf-8"))

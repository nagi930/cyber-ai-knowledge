"""Editorial checks validate the inputs and evidence paths, not model judgments."""
import importlib.util
import json
import re
import subprocess
import sys
import unittest
from datetime import datetime

from knowledge import Knowledge, ROOT


@unittest.skipUnless(importlib.util.find_spec("yaml"), "install editor requirements")
class PracticeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from practice import cases
        cls.items = cases()

    def test_practice_matches_published_pairs(self):
        for task in ("evaluate", "select"):
            kb = Knowledge(task)
            for topic, prefix in (("RSC", "R"), ("SSRF", "S")):
                pair = kb.call("read_example_pair", {"topic": topic})
                field = pair["variant_field"]
                self.assertNotIn(field, pair["fixed"])
                for number, value in enumerate(pair["variants"], start=1):
                    self.assertEqual(self.items[prefix + str(number)], {**pair["fixed"], field: value})
                self.assertEqual(kb.prefetch(topic=topic)["example"], pair)

    def test_one_change_per_comparison(self):
        for a, b, key in [
            ("R1", "R2", "collector_started_at"), ("R1", "R3", "backfill"),
            ("R1", "R4", "backfill"), ("S1", "S2", "processing"),
            ("S2", "S3", "processing"), ("S2", "S4", "processing"),
            ("S2", "S5", "approved_hosts"), ("T1", "T2", "processing"),
        ]:
            with self.subTest(before=a, after=b):
                x, y = self.items[a], self.items[b]
                missing = object()
                diff = {k for k in x.keys() | y.keys() if x.get(k, missing) != y.get(k, missing)}
                self.assertEqual(diff, {key})

    def test_unknown_is_distinct_from_false(self):
        rows = self.items
        self.assertIs(rows["R1"]["backfill"], False)
        self.assertNotIn("backfill", rows["R3"])
        self.assertIs(rows["R4"]["backfill"], True)
        self.assertNotIn("processing", rows["S3"])
        self.assertIsInstance(rows["S4"]["processing"], dict)
        for key in ("R1", "R2", "R3", "R4"):
            row = rows[key]
            when = datetime.fromisoformat(row["request_time"])
            started = datetime.fromisoformat(row["collector_started_at"])
            self.assertIsNotNone(when.tzinfo)
            self.assertEqual(when < started, key != "R2")
            self.assertIsNone(row["match_location"])

    def test_only_input_fields_in_cli_and_no_answer_key(self):
        output = subprocess.check_output([sys.executable, "practice.py", "R3"], cwd=ROOT)
        self.assertEqual(json.loads(output), self.items["R3"])
        for name, row in self.items.items():
            with self.subTest(case=name):
                self.assertFalse({"verdict", "label", "expected_verdict", "answer", "variants",
                                  "topic", "group_id", "basis", "case_id", "rationale"} & row.keys())
                self.assertNotRegex(json.dumps(row, ensure_ascii=False),
                                    "true_positive|false_positive|inconclusive|정탐|오탐|보류")
        for task in ("triage", "evaluate", "select"):
            kb = Knowledge(task)
            self.assertNotIn("demo-reading-004", json.dumps(kb.prefetch(topic="SSRF")))
            self.assertFalse(any(n["path"].startswith("authoring/") for n in kb.nodes.values()))

    def test_review_covers_every_input(self):
        sheet = (ROOT / "authoring/review.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| ([RST][0-9]+) \|.*$", sheet, re.MULTILINE)
        self.assertCountEqual(rows, self.items.keys())
        self.assertEqual(len(rows), 11)
        for topic in ("RSC", "SSRF"):
            for task in ("triage", "evaluate", "select"):
                kb = Knowledge(task)
                route = kb.prefetch(topic=topic)["routes"][0]
                self.assertTrue({"취약점 원리", "반례", "판단 기준"} <=
                                {tag for node in route["nodes"] for tag in node.get("tags", [])})

    def test_editorial_frontmatter_and_headings(self):
        from build import parse
        paths = [ROOT / "AUTHORING.md", ROOT / "README.md", *sorted((ROOT / "authoring").glob("*.md"))]
        for path in paths:
            meta, _, body = parse(path.read_text(encoding="utf-8"))
            self.assertRegex(meta["version"], r"^\d+\.\d+\.\d+$")
            for link in re.findall(r"\]\(([^)]+#[^)]+)\)", body):
                if link.startswith("https://"):
                    continue
                target, anchor = link.split("#", 1)
                text = (path.parent / target).read_text(encoding="utf-8")
                headings = re.findall(r"^#+ (.*)$", text, re.MULTILINE)
                anchors = [re.sub(r"[^\w\s-]", "", h.lower()).strip().replace(" ", "-") for h in headings]
                self.assertIn(anchor, anchors, str(path))

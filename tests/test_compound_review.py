"""Verify grouped evidence and negatives even if both readers make the same mistake."""
import asyncio
from copy import deepcopy
import itertools
import json
from pathlib import Path
import runpy
import unittest

from claim_match import compare_readings
from claim_review import validate_pass
from compound_review import Unproven, parse
from review_prompts import EXTRACT, VERIFY

BASE = Path(__file__).parent / "compound_review"
score = runpy.run_path(str(BASE / "score.py"))
Case = score["common"]["fixture"]()
ROWS = {r["id"]: r for r in score["rows"]()}


def inspect(row):
    kb = Case(row)
    packet = kb.call("claim_material", kb.args)
    return (packet, *(validate_pass(packet, role, row["readings"][role], spec)
                      for role, spec in (("extract", EXTRACT), ("verify", VERIFY))))


class Logic(unittest.TestCase):
    def test_truth_tables(self):
        expressions = {
            "A 그리고 (B 또는 C)": lambda a,b,c,d: a and (b or c),
            "(A 그리고 B) 또는 C": lambda a,b,c,d: (a and b) or c,
            "A 또는 (B 그리고 (C 또는 D))": lambda a,b,c,d: a or (b and (c or d)),
            "(A 또는 B) 그리고 (C 또는 D)": lambda a,b,c,d: (a or b) and (c or d),
            "(A 및 B) 또는 (A 및 C)": lambda a,b,c,d: (a and b) or (a and c),
        }
        for expression, oracle in expressions.items():
            groups = parse(expression)
            for flags in itertools.product([False, True], repeat=4):
                enabled = {name for name, flag in zip("ABCD", flags) if flag}
                self.assertEqual(any(set(g) <= enabled for g in groups), oracle(*flags),
                                 (expression, flags))

    def test_no_guesses_or_incomplete_products(self):
        five = " 그리고 ".join(f"(A{i} 또는 B{i})" for i in range(5))
        for text in ("", "A 그리고 B 또는 C", "A 또는 (B", "(A) B", "A 또는 A",
                     "A 또는 (A 그리고 B)", "A 그리고 A", "A OR B AND C", "A 혹은 ()",
                     "A 또는 ", "(A 그리고 B))", "A 그리고 (B 또는 C) D",
                     "(" * 9 + "A" + ")" * 9, five):
            with self.subTest(text=text), self.assertRaises(Unproven):
                parse(text)

    def test_all_live_rows_and_first_passes(self):
        actual = asyncio.run(score["evaluate"]())
        self.assertEqual(actual, json.loads((BASE / "results.json").read_text()))
        self.assertEqual(len(ROWS), 18)
        for record in actual["cases"]:
            self.assertEqual(record["current"], record["live"])
            self.assertEqual(record["current"]["status"], record["expected"])
            self.assertEqual(bool(record["diagnostic"]), record["expected"] == "needs_review")
        self.assertEqual(actual["summary"]["holdout"]["baseline"]["correct"], 5)
        self.assertEqual(actual["summary"]["holdout"]["current"]["correct"], 6)

    def test_no_model_flags_needed_to_detect_nine_defects(self):
        for row in ROWS.values():
            if not row["defect"]:
                continue
            with self.subTest(case=row["id"]):
                # Validated facts contain no issues, counterexamples or answer keys.
                packet, a, b = inspect(row)
                for left, right in ((a, b), (b, a), (a, a), (b, b)):
                    errors, notes = compare_readings(left, right, packet)
                    self.assertEqual([e["code"] for e in errors], ["unproven_rule"])
                    self.assertFalse(notes)

    def test_logic_reconstruction_is_symmetric_and_read_only(self):
        for row in ROWS.values():
            if row["defect"]:
                continue
            packet, a, b = inspect(row)
            snapshot = deepcopy((packet, a, b))
            problems, notes = compare_readings(a, b, packet)
            self.assertFalse(problems)
            issues, reversed_notes = compare_readings(b[::-1], a[::-1], packet)
            self.assertFalse(issues)
            self.assertEqual(notes[0]["cases"], reversed_notes[0]["cases"])
            self.assertEqual(snapshot, (packet, a, b))

    def test_three_sources_with_distinct_roles(self):
        packet, a, b = inspect(ROWS["05"])
        _, notes = compare_readings(a, b, packet)
        self.assertEqual(len(notes[0]["cases"]), 2)
        for case in notes[0]["cases"]:
            self.assertEqual(case["statement"], ["D1", "S1.1"])
            self.assertEqual(case["condition_units"]["실명 확인"], ["D1", "S2.1"])
            self.assertEqual(case["exception_units"], [["D2", "S3.1"]])
            self.assertEqual(case["excluding"], "공휴일")
        for role in ("statement", "condition", "exception"):
            changed = deepcopy(b)
            changed[0][role][0]["source_unit"] = "S3.1" if role != "exception" else "S2.1"
            self.assertTrue(compare_readings(a, changed, packet)[0])
        changed = deepcopy(b)
        changed[0]["exception"] = []
        changed[0]["scope"] = changed[0]["scope"].split(" / ")[0]
        self.assertTrue(compare_readings(a, changed, packet)[0])

    def test_two_sources_do_not_cancel_each_other(self):
        packet, a, b = inspect(ROWS["14"])
        _, notes = compare_readings(a, b, packet)
        for case in notes[0]["cases"]:
            self.assertEqual(case["condition_units"]["안전 서약"], ["D1", "S3.1"])
            self.assertEqual(case["condition_units"]["출입 등록"], ["D1", "S2.1"])
        # A repeated condition in a second source is ambiguous, not a second alternative.
        packet["sources"][2]["units"]["S3.1"]["text"] = packet["sources"][1]["units"]["S2.1"]["text"]
        self.assertTrue(compare_readings(a, b, packet)[0])

    def test_corroborated_omission_cannot_advance_even_when_text_is_identical(self):
        row = deepcopy(ROWS["01"])
        for reading in row["readings"].values():
            for claim in reading["claims"]:
                claim["scope"] = claim["scope"].replace("이용 등록 그리고 ", "")
                claim["proof"] = [p for p in claim["proof"] if p["quote"] != "이용 등록"]
        packet, a, _ = inspect(row)
        self.assertEqual(compare_readings(a, a), ([], []))
        self.assertTrue(compare_readings(a, a, packet)[0])
        for policy in ("always", "selective"):
            r = asyncio.run(Case(row).assess(policy))
            self.assertEqual(r["route"]["roles_run"], ["extract", "verify"])
            self.assertEqual(r["status"], "needs_review")
            self.assertEqual([p["code"] for p in r["problems"]], ["unproven_rule"])
            self.assertFalse(r["candidates"])
            self.assertNotIn("comparison", r)

    def test_missing_or_duplicate_paths_and_modality(self):
        packet, a, b = inspect(ROWS["02"])
        self.assertEqual(len(b), 4)
        for changed in (b[:-1], b + b[:1], [*b[:-1], b[0]], [dict(c, mode="obligation") for c in b]):
            self.assertTrue(compare_readings(changed, changed, packet)[0])

    def test_counterexamples_show_direction_and_exact_boundary(self):
        for i, boundary, applies in (("07", "", True), ("08", "", True), ("10", "", False),
                                     ("12", "10건", True), ("17", "5년", False), ("18", "", True)):
            packet, a, b = inspect(ROWS[i])
            errors, _ = compare_readings(a, b, packet)
            example = errors[0]["counterexample"]
            self.assertEqual(example["boundary"], boundary)
            self.assertEqual(example["document_applies"], applies)
            self.assertEqual(example["source_applies"], not applies)
            self.assertFalse(set(example["satisfied"]) & set(example["unsatisfied"]))
        packet, a, b = inspect(ROWS["11"])
        error = compare_readings(a, b, packet)[0][0]
        self.assertEqual(error["source_exclusion"], "청강생")
        self.assertEqual(error["document_exclusion"], "")

    def test_only_one_reader_uses_parentheses(self):
        # Neither original needs parentheses. Both sides list two independent clauses.
        row = deepcopy(ROWS["15"])
        row["sources"] = [row["document"]]
        for reader in row["readings"].values():
            for c in reader["claims"]:
                for p in c["proof"]:
                    p["source_unit"] = "S1." + p["unit"][1:]
                    p["source_quote"] = p["quote"]
            for check in reader.get("checks", []):
                check["source_unit"] = "S1." + check["unit"][1:]
        packet, a, b = inspect(row)
        problems, notes = compare_readings(a, b, packet)
        self.assertFalse(problems)
        self.assertEqual(notes[0]["reason"], "compound_cases")

    def test_standalone_fact_and_incomplete_connectors(self):
        from compound_review import active
        from claim_review import units
        material = dict(document=dict(units=units("가입에는 동의가 필요하다.", "D")),
                        sources=[dict(units=units("가입에는 동의가 필요하다.", "S1."))])
        self.assertFalse(active(material))
        for malformed in ("A 또는", "그리고 A", "A 그리고 (B 또는)", "(A 혹은) 그리고 C"):
            with self.assertRaises(Unproven):
                parse(malformed)

    def test_nested_scope_is_not_inferred_from_irrelevant_manual_entries(self):
        from compound_review import active
        packet, a, _ = inspect(ROWS["01"])
        packet["document"]["units"]["D1"]["text"] = "이용 등록 시 사물함을 개방할 수 있다."
        entries = packet["sources"][0]["units"]
        entries["S1.1"]["text"] = packet["document"]["units"]["D1"]["text"]
        entries["S1.2"] = dict(section="다른 업무", line=2, text="전시실 관람에는 사전 예약이 필요하다.")
        simple = [dict(a[0], scope="이용 등록")]
        self.assertFalse(active(packet, simple))
        entries["S1.2"]["text"] = "사물함 개방에는 사전 예약이 필요하다."
        self.assertTrue(active(packet, simple))
        self.assertTrue(compare_readings(simple, simple, packet)[0])

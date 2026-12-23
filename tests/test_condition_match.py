"""Compare real, frozen responses and negative controls with no model warnings."""
import asyncio
from copy import deepcopy
import json
from pathlib import Path
import runpy
import unittest

from claim_match import compare_readings
from claim_review import validate_pass, missing_limits
from review_prompts import EXTRACT, VERIFY

BASE = Path(__file__).parent / "semantic_review"
score = runpy.run_path(str(BASE / "score.py"))
Case = score["fixture"]()
ROWS = {r["id"]:r for r in score["rows"]()}


def readings(row):
    kb = Case(row)
    packet = kb.call("claim_material", kb.args)
    return (packet, *(validate_pass(packet, role, row["readings"][role], spec)
                      for role, spec in (("extract", EXTRACT), ("verify", VERIFY))))


class Conditions(unittest.TestCase):
    def assert_disputed(self, packet, a, b):
        for left, right in ((a, b), (b, a)):
            conflicts, _ = compare_readings(left, right, packet)
            self.assertTrue(conflicts)
            self.assertTrue(all(p["code"] == "disagreement" for p in conflicts))

    def test_first_submissions_and_held_out_set(self):
        result = asyncio.run(score["evaluate"]())
        self.assertEqual(result, json.loads((BASE / "results.json").read_text()))
        self.assertEqual(len(ROWS), 18)
        self.assertEqual(result["summary"]["development"]["live"]["correct"], 10)
        self.assertEqual(result["summary"]["holdout"]["current"]["correct"], 5)
        self.assertEqual(result["summary"]["all"]["current"]["unsafe_passes"], 0)
        self.assertEqual(result["summary"]["all"]["current"]["unequal_counts_resolved"], 8)
        for row in result["cases"]:
            if row["stage"] == "holdout":
                self.assertEqual(row["live"], row["current"])
            if row["expected"] == "needs_review":
                self.assertIn("unresolved", row["current"]["problems"])
            self.assertNotIn("invalid_reading", row["current"]["problems"])

    def test_symmetric_grouping_and_trace(self):
        for i in ("01", "02", "03", "04", "05", "06", "08", "13", "15"):
            packet, a, b = readings(ROWS[i])
            saved = deepcopy((packet, a, b))
            self.assertTrue(compare_readings(a, b)[0])
            for left, right in ((a, b), (b[::-1], a[::-1])):
                with self.subTest(i=i):
                    conflicts, notes = compare_readings(left, right, packet)
                    self.assertFalse(conflicts)
                    note, = notes
                    self.assertEqual(note["reason"], "same_cases")
                    self.assertEqual(note["claims"], [len(left), len(right)])
                    self.assertEqual(len(note["cases"]), max(len(left), len(right)))
                    if i == "03":
                        self.assertEqual(len(note["cases"][0]["all_of"]), 2)
                    if i == "06":
                        self.assertEqual({tuple(c["statement"]) for c in note["cases"]},
                                         {("D1", "S1.1"), ("D2", "S2.1")})
            self.assertEqual(saved, (packet, a, b))

    def test_missing_duplicate_or_reordered_options(self):
        packet, a, b = readings(ROWS["05"])
        changed = dict(a[0], scope=" 또는 ".join(reversed(a[0]["scope"].split(" 또는 "))))
        self.assertFalse(compare_readings([changed], b, packet)[0])
        self.assert_disputed(packet, a, b[:-1])
        self.assert_disputed(packet, a, b + [b[0]])
        self.assert_disputed(packet, a, [*b[:-1], b[0]])

    def test_joint_requirements_are_never_separate_permissions(self):
        packet, a, b = readings(ROWS["03"])
        both = b[0]
        singles = [dict(both, scope=p["quote"], condition=[p]) for p in both["condition"]]
        self.assert_disputed(packet, a, singles)
        alternative = dict(both, scope=both["scope"].replace(" 그리고 ", " 또는 "))
        self.assert_disputed(packet, [alternative], singles)
        packet, a, b = readings(ROWS["01"])
        combined = dict(a[0], scope=a[0]["scope"].replace(" 또는 ", " 그리고 "))
        self.assert_disputed(packet, [combined], b)

    def test_other_fields_and_grounding_survive_splitting(self):
        packet, a, b = readings(ROWS["01"])
        for field, value in (("mode", "prohibition"), ("mode", "obligation"),
                             ("subject", "기타 시설"), ("property", "취소"),
                             ("value", "편집실을 예약할 수 없다."), ("source_ids", ["OTHER"]),
                             ("scope", "기록팀만"), ("scope", "모든 팀"), ("condition", [])):
            with self.subTest(field=field):
                self.assert_disputed(packet, a, [dict(b[0], **{field:value}), b[1]])
        packet, a, b = readings(ROWS["06"])
        for role in ("statement", "condition"):
            changed = deepcopy(b)
            for i in (0, 1):
                changed[i][role][0]["source_unit"] = b[1-i][role][0]["source_unit"]
                changed[i]["source_ids"] = sorted(b[i]["source_ids"] + b[1-i]["source_ids"])
            self.assert_disputed(packet, a, changed)

    def test_source_cannot_hide_a_term_operator_or_numeric_boundary(self):
        for original, changed in (("10명 미만", "10명 이하"), ("2주 전", "2주 후"),
                                  ("신청 완료", "미신청 완료"), ("발급 가능", "발급 불가")):
            row = json.loads(json.dumps(ROWS["01"], ensure_ascii=False).replace("기록팀", original))
            packet, a, b = readings(row)
            self.assertFalse(compare_readings(a, b, packet)[0])
            for altered in (changed, original + " 그리고 추가 조건", original + "만"):
                packet["sources"][0]["units"]["S1.1"]["text"] = row["sources"][0].replace(original, altered)
                self.assert_disputed(packet, a, b)
        for operator in (" 및 ", " 또는 제3팀 또는 ", " 또는 별도 승인 후 "):
            row = deepcopy(ROWS["01"])
            packet, a, b = readings(row)
            packet["sources"][0]["units"]["S1.1"]["text"] = row["sources"][0].replace(" 또는 ", operator)
            self.assert_disputed(packet, a, b)

    def test_short_exception_cannot_mask_a_missing_or_changed_exclusion(self):
        packet, a, b = readings(ROWS["04"])
        self.assertFalse(list(missing_limits(packet, b)))
        for scope, exceptions in ((b[0]["scope"].split(" / ")[0], []),
                                  (b[0]["scope"].replace("휴관일", "평일"), b[0]["exception"]),
                                  (b[0]["scope"], [])):
            self.assert_disputed(packet, a, [dict(b[0], scope=scope, exception=exceptions), b[1]])
        for text in ("휴관일은 제외하지 않는다.", "휴관일은 제외한다는 해석을 철회한다.", "임시 휴관일은 제외한다."):
            packet["sources"][0]["units"]["S1.2"]["text"] = text
            self.assertTrue(list(missing_limits(packet, b)))
            self.assert_disputed(packet, a, b)

    def test_disputed_groups_cannot_borrow_agreement_or_cancel_an_issue(self):
        packet, a, b = readings(ROWS["01"])
        self.assert_disputed(packet, a + [dict(a[0], mode="prohibition")], b)
        changed = deepcopy(ROWS["01"])
        changed["readings"]["verify"]["issues"] = [dict(unit="D1", reason="별도 원본 확인 필요")]
        result = asyncio.run(Case(changed).assess("always"))
        self.assertEqual(result["status"], "needs_review")
        self.assertEqual(result["wording"][0]["reason"], "same_cases")
        self.assertEqual(result["candidates"], [])
        self.assertNotIn("comparison", result)

    def test_restriction_in_conclusion_stays_visible(self):
        packet, a, b = readings(ROWS["14"])
        self.assert_disputed(packet, a, b)
        result = asyncio.run(Case(ROWS["14"]).assess("always"))
        self.assertIn("value", result["problems"][0]["fields"])
        self.assertFalse(result["candidates"])

    def test_two_different_partitions_of_three_options(self):
        packet, _, singles = readings(ROWS["05"])
        def combine(first, second):
            return dict(first, scope=first["scope"] + " 또는 " + second["scope"],
                        condition=first["condition"] + second["condition"])
        one, two, three = singles
        left = [combine(one, two), three]
        right = [one, combine(two, three)]
        conflicts, notes = compare_readings(left, right, packet)
        self.assertFalse(conflicts)
        self.assertEqual(notes[0]["claims"], [2, 2])
        self.assertEqual(len(notes[0]["cases"]), 3)
        self.assert_disputed(packet, left, [one, combine(one, three)])

    def test_literal_substrings_can_still_drop_a_boundary(self):
        row = json.loads(json.dumps(ROWS["01"], ensure_ascii=False).replace("기록팀", "10명 미만"))
        # Every quote is a true substring. Omitting the boundary still changes the rule.
        target = next(c for c in row["readings"]["verify"]["claims"] if c["scope"] == "10명 미만")
        target["scope"] = "10명"
        proof = next(p for p in target["proof"] if p["role"] == "condition")
        proof.update(quote="10명", source_quote="10명")
        packet, a, b = readings(row)
        self.assert_disputed(packet, a, b)
        result = asyncio.run(Case(row).assess("always"))
        self.assertEqual([p["code"] for p in result["problems"]], ["disagreement"])
        self.assertFalse(result["candidates"])

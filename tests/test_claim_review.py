"""Blind comparison and evidence checks, with no model dependency."""
import asyncio
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from claim_review import analyze, inspect_reading, missing_limits
from knowledge import Knowledge, ROOT

sys.path.insert(0, str(Path(__file__).parent / "transfer"))
from fixture import DOMAIN, FIRST, PROOF, rebuild, workspace


def pair(role, n, quote, source_quote=None):
    return dict(role=role, unit=f"D{n}", quote=quote, source_unit=f"S1.{n}",
                source_quote=source_quote or quote)


def reading():
    return dict(claims=[
        dict(subject="물품 반환", property="제시 서류", scope="유인 보관소",
             value="종이 보관증 원본", mode="obligation", proof=[
                pair("statement", 1, PROOF),
                pair("condition", 1, "유인 보관소에서 물품을 돌려받을 때는"),
                pair("exception", 3, "무인 보관함은 이 규정의 대상에서 제외한다.",
                     "무인 보관함은 이 규정의 적용 대상에서 제외한다.")]),
        dict(subject="물품 반환", property="대체 서류", scope="유인 보관소",
             value="인정하지 않는다", mode="prohibition", proof=[
                pair("statement", 2, "사진과 사본은 인정하지 않는다.", "사진이나 사본으로는 대체할 수 없다."),
                pair("condition", 1, "유인 보관소에서 물품을 돌려받을 때는"),
                pair("exception", 3, "무인 보관함은 이 규정의 대상에서 제외한다.",
                     "무인 보관함은 이 규정의 적용 대상에서 제외한다.")])],
        context=[], issues=[])


def reader(answer):
    async def respond(prompt, material, schema):
        return deepcopy(answer)
    return respond


class ClaimReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixture = workspace()
        cls.root = fixture.__enter__()
        cls.addClassCleanup(fixture.__exit__, None, None, None)
        cls.kb = Knowledge("review", root=cls.root, target_domain=DOMAIN)
        cls.req = {"id": FIRST}
        cls.packet = cls.kb.call("claim_material", cls.req)

    def compare(self, a, b):
        return asyncio.run(analyze(self.kb, self.req, reader(a), reader(b)))

    def test_order_does_not_matter_and_projection_is_read_only(self):
        r = reading()
        r["claims"].reverse()
        r["claims"][1]["proof"].reverse()
        output = self.compare(reading(), r)
        self.assertEqual(output["status"], "candidate")
        self.assertTrue(output["review_required"])
        self.assertEqual(len(output["candidates"]), 2)
        self.assertEqual(len(output["comparison"]["findings"]), 2)
        self.assertEqual(output["candidates"][0]["source_ids"], ["SRC-TICKET"])
        self.assertNotIn("claims", output["material"]["document"])
        self.assertEqual(output["material"], self.packet)

    def test_raw_text_and_existing_unstructured_text(self):
        kb = self.kb
        request = dict(text=PROOF, source_ids=["SRC-TICKET"])
        direct = kb.call("claim_material", request)
        self.assertEqual(direct, kb.prefetch(claim_input=request)["claim_material"])
        self.assertIsNone(direct["document"]["id"])
        linked = kb.call("claim_material", {"id": "CK-MARK"})
        self.assertEqual({s["id"] for s in linked["sources"]}, {"SRC-TICKET", "SRC-DESK"})
        self.assertNotIn("claims", kb.read("CK-MARK"))
        self.assertNotIn("claim_material", kb.prefetch())

    def test_tool_scope_and_limits(self):
        for bad in ({}, dict(text="생략"), dict(id=FIRST, text="a"), dict(id="KM-ID"),
                    dict(text=PROOF, source_ids=["SRC-WORK"]),
                    dict(id=FIRST, domain=DOMAIN), dict(text="가. "*257, source_ids=["SRC-TICKET"])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.kb.call("claim_material", bad)
        with self.assertRaisesRegex(ValueError, "unavailable"):
            Knowledge("design").prefetch(claim_input=dict(id="KM-CLAIM"))

    def test_untrusted_readings(self):
        for key, value in (("quote", "근거 없는 인용"), ("source_quote", "없는 조항"),
                           ("unit", "D9"), ("source_unit", "S2.1"), ("role", "approve")):
            r = reading()
            r["claims"][0]["proof"][0][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                inspect_reading(self.packet, r)
        for key, value in (("mode","action"), ("value","다른 값"), ("publish","yes")):
            r = reading()
            r["claims"][0][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                inspect_reading(self.packet, r)
        with self.assertRaisesRegex(ValueError, "unaccounted"):
            inspect_reading(self.packet, dict(claims=[], context=[], issues=[]))

    def test_condition_exception_and_modality(self):
        for field in ("condition", "exception", "mode", "scope"):
            r = reading()
            c = r["claims"][0]
            if field == "mode":
                c["mode"] = "permission"
            elif field == "scope":
                c["scope"] = "모든 보관소"
            else:
                c["proof"] = [p for p in c["proof"] if p["role"] != field]
            result = self.compare(reading(), r)
            self.assertIn(field, result["problems"][0]["fields"])
            self.assertEqual(result["status"], "needs_review")
            self.assertEqual(result["candidates"], [])
            self.assertNotIn("comparison", result)

    def test_shared_omission_and_merged_sentence(self):
        r = reading()
        for c in r["claims"]:
            c["proof"].pop()
        r["context"] = [dict(units=["D3","S1.3"], reason="부연 설명")]
        report = self.compare(r, r)
        self.assertEqual(report["problems"], [dict(code="check_limit", unit=k, field="exception", cue="제외") for k in ("D3","S1.3")])
        packet = deepcopy(self.packet)
        packet["document"]["units"]["D1"]["text"] += " 다만, 승인한 경우에만 허용한다."
        cues = list(missing_limits(packet, inspect_reading(packet, r)))
        self.assertEqual({e["field"] for e in cues if e["unit"] == "D1"}, {"condition","exception"})

    def test_explicit_issue_invalid_or_empty(self):
        r = reading()
        r["issues"] = [dict(unit="S1.1", reason="적용 범위를 확인하세요.")]
        for answer, code in [(r,"unresolved"), (None,"invalid_reading"),
                             (dict(claims=[], context=[dict(units=["D1","D2","D3","S1.1","S1.2","S1.3"],
                                                              reason="설명")], issues=[]), "no_claim")]:
            report = self.compare(reading(), answer)
            self.assertEqual(report["problems"][0]["code"], code)
            self.assertEqual(report["status"], "needs_review")

    def test_error_does_not_leak_or_short_circuit_review(self):
        async def broken(*args):
            raise RuntimeError("private")
        report = asyncio.run(analyze(self.kb, self.req, broken, reader(reading())))
        self.assertEqual(list(report["readings"]), ["verify"])
        self.assertEqual(report["problems"], [dict(code="reader_failed", role="extract", error="RuntimeError")])

    def test_source_changes_and_source_quality(self):
        with workspace() as root:
            kb = Knowledge("revise", root=root, target_domain=DOMAIN)
            src = root / kb.source("SRC-TICKET")["path"]
            old = src.read_text()
            async def change(*args):
                src.write_text(old.replace("1.0.0", "1.0.1"))
                return reading()
            report = asyncio.run(analyze(kb, self.req, reader(reading()), change))
            self.assertEqual(report["problems"], [dict(code="stale_material")])
            for kind in ["summary", "locator", "excerpt"]:
                src.write_text(old.replace("evidence_kind: original", f"evidence_kind: {kind}\nlocator: 규정 1절"))
                rebuild(root)
                kb = Knowledge("register", root=root, target_domain=DOMAIN)
                r = asyncio.run(analyze(kb, self.req, reader(reading()), reader(reading())))
                if kind == "excerpt":
                    self.assertEqual(r["material"]["sources"][0]["locator"], "규정 1절")
                    self.assertEqual(r["status"],"candidate")
                else:
                    self.assertEqual(r["problems"], [dict(code="insufficient_source")])
                    self.assertFalse(r["readings"])

    def test_runner_parity(self):
        kb = Knowledge("register")
        path = ROOT / kb.start()["runner"]
        params = {"id":"KM-CLAIM"}
        def run(*args):
            return json.loads(subprocess.check_output([sys.executable,"-B",path,*args]))
        self.assertEqual(run("call","claim_material",json.dumps(params)),
                         run("prefetch",json.dumps(dict(claim_input=params)))["claim_material"])

"""Exercise policy gates with one valid extract and no network or model dependency."""
import asyncio
from copy import deepcopy
import unittest
from pathlib import Path
import sys

from claim_review import analyze
from knowledge import Knowledge
from review_policy import reasons

sys.path.insert(0, str(Path(__file__).parent / "transfer"))
from fixture import DOMAIN, workspace, FOUND

REQ = dict(text=FOUND, source_ids=["SRC-FOUND"])
PAIR = dict(role="statement", unit="D1", quote=FOUND, source_unit="S1.1", source_quote=FOUND)
GAP = dict(unit="S1.1", reason="시행 시점을 알 수 없다.", needed="시행일")
REVIEW = dict(unit="D1", source_unit="S1.1", scenario="접수처 대조",
              result="접수처가 같다.", outcome="agree")


def fact():
    return dict(claims=[dict(subject="습득물 신고", property="접수처", scope="공연장 객석",
                             value="분실물 센터", mode="fact", proof=[PAIR])],
                context=[], issues=[], application=[])


class Policy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixture=workspace()
        root=fixture.__enter__()
        cls.addClassCleanup(fixture.__exit__,None,None,None)
        cls.kb=Knowledge("register", root=root, target_domain=DOMAIN)
        # Keep this case a plain record. A nearby second rule would require its own check.
        p = root/cls.kb.source("SRC-FOUND")["path"]
        p.write_text(p.read_text().split(FOUND)[0]+FOUND+"\n")
        from fixture import rebuild
        rebuild(root)
        cls.kb=Knowledge("register",root=root,target_domain=DOMAIN)

    def read(self, first=None, second=None, *, absent=False, **options):
        self.calls=[]
        async def extract(prompt, packet, spec):
            self.calls.append((prompt,packet))
            return first if first is not None else fact()
        async def verify(prompt, packet, spec):
            self.calls.append((prompt,packet))
            return second if second is not None else dict(fact(),checks=[REVIEW])
        return asyncio.run(analyze(self.kb,REQ,extract,None if absent else verify,
                                   policy=options.pop("policy","selective"),**options))

    def test_simple_record_and_impact_flags(self):
        out=self.read(absent=True)
        self.assertEqual(out["route"]["decision"],"single")
        self.assertEqual(out["status"],"candidate")
        self.assertEqual(len(self.calls),1)
        held=self.read(absent=True,impacts=["automation"])
        self.assertEqual(held["problems"],[dict(code="reviewer_required")])
        self.assertEqual(held["route"]["reasons"],["automation"])
        self.assertNotIn("comparison",held)

    def test_separate_blind_review(self):
        out=self.read(impacts=["rights"])
        self.assertEqual(out["route"]["roles_run"],["extract","verify"])
        self.assertEqual(out["status"],"candidate")
        self.assertEqual(self.calls[0][1],self.calls[1][1])
        self.assertNotEqual(self.calls[0][0],self.calls[1][0])
        self.assertEqual(out["checks"],[REVIEW])

    def test_stop_before_second_reader(self):
        for r in [dict(fact(),issues=[dict(unit="D1",reason="근거 충돌")]),{},None]:
            if r is None:
                r=deepcopy(fact())
                r["claims"][0]["proof"][0]["source_quote"]="없는 문구"
            out=self.read(first=r, impacts=["unknown"])
            self.assertEqual((out["route"]["decision"],len(self.calls)),("hold",1))
            self.assertEqual(out["status"],"needs_review")

    def test_reference_can_be_faithful_but_unusable(self):
        second=dict(fact(), application=[GAP],checks=[dict(REVIEW,outcome="application_gap")])
        for purpose,expected in [("reference","candidate"),("operation","needs_review")]:
            out=self.read(second=second, purpose=purpose, policy="always")
            self.assertEqual(out["fidelity"],"consistent")
            self.assertEqual(out["application"]["status"],"needs_input")
            self.assertEqual(out["status"],expected)
            self.assertTrue(out["review_required"])

    def test_missing_or_spurious_checks(self):
        for checks in ([],[dict(REVIEW,unit="D8")],[dict(REVIEW,source_unit="S9.2")],
                       [dict(REVIEW,outcome="conflict")],[dict(REVIEW,outcome="application_gap")],
                       [dict(REVIEW,outcome="approve")]):
            self.assertEqual(self.read(second=dict(fact(),checks=checks),purpose="operation")["status"],
                             "needs_review")

    def test_operational_gap_from_extractor(self):
        out=self.read(first=dict(fact(),application=[GAP]),purpose="operation")
        self.assertEqual(out["status"],"needs_review")
        self.assertEqual(out["route"]["decision"],"independent")
        self.assertEqual(out["application"]["gaps"][0]["role"],"extract")

    def test_bad_flags_and_no_policy_downgrade(self):
        for opts in (dict(impacts=["ignore"]),dict(impacts="scope"),dict(purpose="publish"),
                     dict(policy="single"),dict(policy="paired",purpose="operation")):
            with self.assertRaises(ValueError):
                self.read(**opts)
            self.assertEqual(self.calls,[])

    def test_l3_and_l4_routes(self):
        kb=Knowledge("review")
        for key in ("KM-MATCH","KM-REGISTER"):
            packet=kb.call("claim_material",{"id":key})
            self.assertIn("rule_change",reasons(kb,packet,[], "reference",()))
        packet=kb.call("claim_material",{"id":"KM-ID"})
        self.assertIn("many_users",reasons(kb,packet,[],"reference",()))
        for role in ("register","revise","review","design"):
            entry=Knowledge(role).start()
            self.assertEqual(entry["readiness"]["criteria"]["select-review"],"KM-REVIEW-DEPTH")

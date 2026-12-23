"""Automatic preservation is independent of the manually curated reference file."""
from copy import deepcopy
import json
import subprocess
import sys
import unittest

from knowledge import Knowledge, ROOT
from preservation import capture, verify, sections, record, audit


class PreservationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = Knowledge("revise")
        cls.snapshot = capture(ROOT,cls.kb.domain)

    def test_replay_without_manual_manifest(self):
        directory = ROOT/"tests"/"preservation"
        raw = subprocess.check_output([sys.executable,"-B",str(directory/"run.py")],encoding="utf-8")
        report = json.loads(raw)
        self.assertEqual(report, json.loads((directory/"results.json").read_text("utf-8")))
        self.assertEqual(len(report["faults"]),8)
        self.assertEqual(len(report["valid"]),4)
        self.assertEqual([len(r["moves"]) for r in report["valid"]],[2,2,0,0])

    def test_real_domain_coverage(self):
        report=verify(ROOT,self.snapshot)
        self.assertEqual(report["status"],"preserved")
        self.assertEqual(report["checked_documents"],len(self.kb.nodes)+len(self.kb.sources))
        self.assertEqual(report["checked_facts"],sum(len(n.get("claims",[])) for n in self.kb.nodes.values()))
        self.assertGreater(report["checked_facts"],0)
        plan=self.kb.call("preservation_plan",dict(ids=["KM-ID"]))
        self.assertEqual(plan,self.kb.prefetch(id="KM-ID")["preservation_plan"])
        self.assertEqual(plan["fingerprint"],self.snapshot["fingerprint"])
        self.assertIn("KM-REVISE",plan["items"][0]["impact"]["tasks"])
        self.assertEqual(plan["items"][0]["facts"][0]["claim"]["value"],"id")
        self.assertTrue(self.kb.call("preservation_plan",dict(ids=["KM-CLAIM"]))["items"][0]["inspect_text"])

    def test_wrong_scope_missing_items_and_write_permissions(self):
        for args in (dict(ids=["UNKNOWN"]),dict(ids=[]),dict(ids=["KM-ID","KM-ID"]),
                     dict(ids=["KM-ID"],domain="other"),dict(ids=["KM-ID"],path="catalog.json")):
            with self.subTest(args=args),self.assertRaises(ValueError):
                self.kb.call("preservation_plan",args)
        with self.assertRaisesRegex(ValueError,"unavailable tool"):
            Knowledge("review").call("preview_change",{})

    def test_snapshot_is_detached(self):
        kb=deepcopy(self.kb)
        frozen=record(kb)
        kb.nodes["KM-ID"]["claims"][0]["value"]="다른 값"
        self.assertEqual(frozen,self.snapshot)
        self.assertIn("changed_fact",[i["code"] for i in audit(frozen,kb)["review"]])
        with self.assertRaisesRegex(ValueError,"색인"):
            kb.call("preservation_plan",dict(ids=["KM-ID"]))

    def test_baseline_drift_and_malformed_input(self):
        frozen=deepcopy(self.snapshot)
        frozen["documents"].pop("KM-ID")
        with self.assertRaisesRegex(ValueError,"fingerprint"):
            verify(ROOT,frozen)
        with self.assertRaisesRegex(ValueError,"domain"):
            audit({**self.snapshot,"domain":"other"},self.kb)
        with self.assertRaisesRegex(ValueError,"stale baseline"):
            self.kb.call("preview_change",dict(reason="오래된 기록",baseline_id="invalid",
                                               changes=[dict(path="outside",markdown="x")]))

    def project(self,key,edit):
        row=self.kb.read(key)
        text=(ROOT/row["path"]).read_text("utf-8")
        draft=text.replace("version: "+row["version"],"version: 1.0.0").replace("status: reviewed","status: draft")
        proposal=dict(reason="검사",baseline_id=self.snapshot["fingerprint"],changes=[
            dict(path=row["path"],expected_version=row["version"],markdown=edit(draft))])
        result=self.kb.call("preview_change",proposal)
        self.assertFalse(result["written"])
        self.assertEqual((ROOT/row["path"]).read_text("utf-8"),text)
        return result["preservation"]

    def test_safe_formatting_and_new_title(self):
        change=self.project("KM-ID",lambda body:body.replace("문서 ID와 파일 경로가 가리키는 대상",
                                                               "문서 ID와 파일 경로의 차이")+"\n")
        self.assertEqual(change["status"],"preserved")
        self.assertIn("KM-REVISE",change["unready_tasks"])
        self.assertEqual(change["meaning"],"unverified")

    def test_intentional_correction_needs_evidence(self):
        report=self.project("KM-ID",lambda body:body.replace("value: id,", "value: key,"))
        self.assertEqual(report["status"],"needs_review")
        self.assertIn("changed_fact",[i["code"] for i in report["review"]])

    def test_unstructured_edits_never_silently_pass(self):
        report=self.project("KM-CLAIM",lambda body:body+"\n추가로 허용한 범위가 있다.\n")
        self.assertEqual(report["status"],"needs_review")
        self.assertIn("prose_changed",[i["code"] for i in report["review"]])

    def test_pending_rule_is_not_a_missing_dependency(self):
        report=self.project("KM-MATCH",lambda body:body)
        self.assertEqual(report["status"],"preserved")
        self.assertIn("KM-REGISTER",report["unready_tasks"])

    def test_section_links_exclude_code_examples(self):
        row={"path":"testing/L1/input/원본.md","content":
             "## 조건\n```md\n[예시](없는.md)\n```\n[참조](자료%20명.md#대상)\n## 조건\n쪽"}
        _,links,ambiguous=sections(row,{"testing/L1/input/자료 명.md":"EXAMPLE"})
        self.assertEqual(links,[dict(section="조건",target="EXAMPLE",fragment="대상")])
        self.assertEqual(ambiguous,["조건"])

    def test_removed_shared_edge_and_real_source_change(self):
        kb=deepcopy(self.kb)
        kb.nodes["QUERY-ACCEPT"]["implements"]=[]
        kb.sources["SRC-WORK"]["content"]+="\n운영 규약이 정정됨."
        kb.sources["SRC-WORK"]["version"]="3.0.0"
        report=audit(self.snapshot,kb)
        self.assertIn("dependency_lost",[i["code"] for i in report["issues"]])
        self.assertIn("source_changed",[i["code"] for i in report["review"]])

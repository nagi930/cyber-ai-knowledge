import json
import re
import sqlite3
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil

from build import collect, generate
from knowledge import Knowledge, ROOT, DEFAULT


class Workflows(unittest.TestCase):
    def setUp(self):
        self.data = collect(ROOT)
        self.kb = Knowledge(catalog=self.data)

    def test_generated_indexes(self):
        for path, actual in generate().items():
            self.assertEqual((ROOT / path).read_text(), actual, path)

    def test_search_from_file_title_and_id(self):
        for key, r in self.kb.nodes.items():
            p = Path(r["path"])
            filters = {"level": r["level"]} if "level" in r else {"scope": "shared"}
            for q in (key, r["title"], p.name, p.stem, p.stem.replace("-", " ")):
                with self.subTest(key=key, query=q):
                    hits = self.kb.call("search_knowledge", {"query": q, **filters})["results"]
                    self.assertIn(key, [n["id"] for n in hits])
                    self.assertTrue((ROOT / p).is_file())
        self.assertEqual(len(self.kb.search(level="L4")["results"]), 4)

    def test_worker_and_agent(self):
        for task in ("register", "revise", "review", "design"):
            k = Knowledge(task)
            s = k.start()
            self.assertTrue(s["readiness"]["ready"])
            self.assertEqual(s["system"].splitlines()[0], k.entry["title"])
            p = k.prefetch(topic=k.task, id="KM-CLAIM")
            self.assertEqual(p["route"], k.call("trace_basis", {"id": s["id"]}))
            self.assertEqual(p["candidates"], k.search(topic=k.task)["results"])
            self.assertEqual(p["impact"], k.impact("KM-CLAIM"))
            self.assertEqual(p["tools"], [])
            self.assertNotIn("preview_change", Knowledge("review").tools)
            for d in k.entry["decisions"]:
                self.assertIn(s["readiness"]["criteria"][d], [n["id"] for n in p["route"]["nodes"]])

    def test_independent_lower_levels(self):
        # A domain with just one sourced fact, then a principle. No task or topic registry.
        d = deepcopy(self.data)
        d["nodes"] = {"KM-ID": d["nodes"]["KM-ID"]}
        self.assertTrue(Knowledge(catalog=d).assess_task(basis=["KM-ID"])["ready"])
        d["nodes"]["KM-CLAIM"] = self.data["nodes"]["KM-CLAIM"]
        d["nodes"]["TERM-CLAIM"] = self.data["nodes"]["TERM-CLAIM"]
        d["nodes"]["KM-OVERLAP"] = self.data["nodes"]["KM-OVERLAP"]
        self.assertFalse(Knowledge(catalog=d).tasks)

    def test_lookup_without_l3_and_new_decision(self):
        r = self.data["nodes"]["KM-REGISTER"]
        r.update(decisions=[], basis=["KM-ID"])
        self.assertTrue(Knowledge(catalog=self.data).start()["readiness"]["ready"])
        self.assertTrue(self.kb.assess_task(basis=["QUERY-ACCEPT"])["ready"])
        gap = self.kb.assess_task(decisions=["match-claim", "approve-fee"])
        self.assertFalse(gap["ready"])
        self.assertEqual(gap["missing_decisions"], ["approve-fee"])
        self.assertEqual(gap["criteria"], {"match-claim": "KM-MATCH"})

    def test_missing_criterion_despite_other_complete_paths(self):
        for key in ("KM-MATCH", "KM-SOURCE", "KM-SHAPE"):
            data = deepcopy(self.data)
            data["nodes"][key]["status"] = "draft"
            k = Knowledge(catalog=data)
            self.assertFalse(k.assess_task()["ready"])
            self.assertEqual(k.start()["tools"], [])
            self.assertEqual(k.prefetch()["retrieval"], "needs_review")
            with self.assertRaises(ValueError):
                k.call("preview_change", {"reason":"x","changes":[{"path":"a","markdown":"b"}]})

    def test_unreviewed_inputs_and_policy(self):
        self.data["sources"]["SRC-RECORD"]["status"] = "draft"
        self.assertFalse(Knowledge(catalog=self.data).assess_task()["ready"])
        self.data["nodes"]["KM-MATCH"]["rule_kind"] = "policy"
        with self.assertRaisesRegex(ValueError, "authority"):
            Knowledge(catalog=self.data)

    def test_reverse_references_and_reuse(self):
        a, b = Knowledge("register"), Knowledge("revise")
        self.assertEqual(a.assess_task()["criteria"]["match-claim"],
                         b.assess_task()["criteria"]["match-claim"])
        self.assertIn("KM-OVERLAP", a.impact("KM-CLAIM")["direct"])
        self.assertIn("KM-REGISTER", a.impact("SRC-RECORD")["indirect"])
        self.assertIn("QUERY-ACCEPT", a.impact("DATA-REVIEW")["direct"])
        self.assertIn("KM-REVIEW", a.impact("KM-SOURCE")["tasks"])

    def test_partial_duplicate_conflict_and_new_source(self):
        same = self.kb.read("KM-ID")["claims"][0]
        claims = [same, dict(same, property="표시 이름"), dict(same, value="경로"),
                  dict(same, source_ids=["SRC-WORK"]), dict(same, scope="다른 조직")]
        result = self.kb.call("compare_claims", {"claims": claims})
        self.assertEqual([f["action"] for f in result["findings"]],
                         ["reuse_candidate", "inspect_candidates", "check_value", "check_source", "check_scope"])
        self.assertEqual(result, self.kb.prefetch(claims=claims)["comparison"])
        self.assertTrue(result["review_required"])

    def test_preview_preserves_source_and_rejects_stale_and_unauthorized_changes(self):
        r = self.kb.read("KM-ID")
        path = ROOT / r["path"]
        before = path.read_text()
        draft = before.replace("status: reviewed", "status: draft").replace(r["version"], "0.14.1")
        draft += "\n이름이 바뀌어도 인용한 ID가 같으면 같은 원본을 찾는다.\n"
        item = dict(path=r["path"], markdown=draft, expected_version=r["version"])
        args = dict(changes=[item], reason="인용 설명 보완")
        result = self.kb.call("preview_change", args)
        self.assertFalse(result["written"])
        self.assertIn("+이름이", result["diff"])
        self.assertIn("KM-ID", result["impact"])
        self.assertEqual(path.read_text(), before)
        for bad in [dict(item, expected_version="0.1.0"), dict(item, path="../unsafe.md"),
                    dict(item, markdown=before), dict(item, path=self.kb.entry["path"]),
                    dict(item, markdown=draft.replace("SRC-RECORD","MISSING"))]:
            with self.assertRaises(ValueError):
                self.kb.call("preview_change", {**args, "changes": [bad]})
        with self.assertRaises(ValueError):
            Knowledge("review").call("preview_change", args)

    def test_new_draft_does_not_overwrite(self):
        md = (ROOT / self.kb.read("KM-ID")["path"]).read_text()
        new = md.replace("KM-ID", "NEW-ONE").replace("status: reviewed", "status: draft")
        new = re.sub(r"legacy_paths:\n  - .+\n", "", new)
        new = new.replace("# 문서 ID와 파일 경로가 가리키는 대상", "# 문서 제목과 표시 이름")
        path = DEFAULT + "/L1/identification/문서 표시 이름.md"
        r = self.kb.call("preview_change", {"reason": "표시 이름", "changes": [{"markdown": new, "path": path}]})
        self.assertEqual(r["ids"], ["NEW-ONE"])
        self.assertFalse((ROOT / path).exists())

    def test_invalid_structure(self):
        for key, field, value in [("KM-ID", "path", DEFAULT + "/L1/identification/km-id.md"),
                                  ("KM-ID", "title", "KM-ID"),
                                  ("KM-ID", "basis", ["KM-MATCH"]),
                                  ("KM-CLAIM", "basis", ["KM-CLAIM"]),
                                  ("KM-REVIEW", "tools", ["write_file"]),
                                  ("KM-OVERLAP", "basis", ["NOT-FOUND"]),
                                  ("KM-SHAPE", "decision", "match-claim"),
                                  ("KM-RECHECK", "basis", []),
                                  ("KM-AUTH", "source_ids", []),
                                  ("KM-CLAIM", "references", ["KM-ID"])]:
            with self.subTest(key=key, field=field), self.assertRaises(ValueError):
                data = deepcopy(self.data)
                data["nodes"][key][field] = value
                Knowledge(catalog=data)

    def test_query_on_synthetic_reviews(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.execute("create table review_log(review_id integer, proposal_id text, reviewed_at text, outcome text)")
        sql = self.kb.read("QUERY-ACCEPT")["content"].split("```sql\n")[1].split("```")[0]
        t = {"start_utc":"2026-01-01T00:00:00Z", "end_utc":"2026-02-01T00:00:00Z"}
        for i, (key, time, result, expected) in enumerate([
                ("A","start_utc","accept",1), ("A","start_utc","accept",1),
                ("B","end_utc","accept",1), ("B","start_utc","hold",1),
                (None,"start_utc","accept",1), ("","start_utc","accept",1),
                ("B","start_utc","accept",2), ("A","start_utc","revise",2)]):
            db.execute("insert into review_log values(?,?,?,?)", (i, key, t[time], result))
            self.assertEqual(db.execute(sql,t).fetchone(), (expected,))


if __name__ == "__main__":
    unittest.main()

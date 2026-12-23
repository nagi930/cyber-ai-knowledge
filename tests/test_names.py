"""Regression tests for paths, search compatibility, links and projected edits."""
from copy import deepcopy
from pathlib import Path
import unicodedata
import unittest
from urllib.parse import quote

from build import check_links, collect
from knowledge import Knowledge, ROOT
from taxonomy import asset_name


class Names(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = collect(ROOT)
        cls.kb = Knowledge(catalog=cls.data)

    def test_current_and_past_names_resolve_to_current_document(self):
        for group, scope in (("nodes", None), ("sources", "sources")):
            for key, row in self.data[group].items():
                for path in [row["path"], *row.get("legacy_paths", [])]:
                    p = Path(path)
                    for q in (path, quote(path), p.name, p.stem, p.stem.replace(" ", "").replace("-", "")):
                        with self.subTest(key=key, query=q):
                            result = self.kb.search(query=q, scope=scope)["results"][0]
                            self.assertEqual((result["id"], result["path"]), (key, row["path"]))

    def test_aliases_normalization_and_search_boundaries(self):
        for q, key in [("문서ID", "KM-ID"), ("문서   id", "KM-ID"), ("검토이력", "DATA-REVIEW"),
                       ("문서-id와-파일-경로.md", "KM-ID"), ("업무설계", "KM-DESIGN"),
                       ("지식 등록", "KM-REGISTER"), ("지식검토", "KM-REVIEW"), ("지식개정", "KM-REVISE")]:
            with self.subTest(q=q):
                hits = self.kb.search(query=unicodedata.normalize("NFD", q))["results"]
                self.assertEqual(hits[0]["id"], key)
        self.assertEqual(self.kb.search(query=" - - ")["results"], [])
        hits = self.kb.search(query="문서ID", level="L3")["results"]
        self.assertNotIn("KM-ID", {hit["id"] for hit in hits})
        self.assertFalse(any(r["type"] == "source" for r in self.kb.search()["results"]))
        self.assertEqual(self.kb.search(scope="sources", query="문서와연결규약")["results"][0]["id"], "SRC-RECORD")

    def test_new_and_previous_topics(self):
        def ids(topic):
            return {r["id"] for r in self.kb.search(topic=topic)["results"]}
        self.assertIn("KM-ID", ids("identification"))
        self.assertIn("KM-ID", ids("records"))
        self.assertIn("KM-RECHECK", ids("governance"))
        self.assertNotIn("KM-ID", ids("governance"))
        self.assertTrue({"KM-CLAIM", "KM-OVERLAP", "KM-MATCH"} <= ids("duplication"))

    def test_readable_names_and_technical_identifiers(self):
        for name in ["문서 ID와 파일 경로", "ISO 8601-1 날짜 표기", "SQL 조회 범위", "AI 업무 등록"]:
            asset_name(name + ".md", "KM-ID")
        for name in ["문서-id와-파일-경로", "문서  ID", " 문서 ID", "문서 ID ", "문서\tID", "지식_등록",
                     "20261223 업무", "업무 최종", "업무 v2", "문서 문서", "KM-ID", "기타", "123",
                     unicodedata.normalize("NFD", "문서 ID")]:
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "filename"):
                asset_name(name + ".md", "KM-ID")

    def test_legacy_path_cannot_be_reassigned_or_traverse(self):
        doc = self.kb.read("KM-ID")
        for other in [doc["path"].replace(" ID", " id"),
                      doc["legacy_paths"][0], "../records/이름.md", self.kb.read("KM-CLAIM")["path"]]:
            data = deepcopy(self.data)
            data["nodes"]["KM-CLAIM"]["legacy_paths"] = [other]
            with self.subTest(other=other), self.assertRaises(ValueError):
                Knowledge(catalog=data)

    def test_broken_link_anchor_and_obsolete_path(self):
        row = self.kb.read("KM-ID")
        safe = row["path"].replace(" ", "%20")
        check_links(ROOT, {"README.md": f"[문서]({safe})"})
        for target in (safe + "#없는-위치", row["path"], row["legacy_paths"][0],
                       "missing.md", "../out.md", "%2e%2e/out.md"):
            with self.subTest(target=target), self.assertRaises(ValueError):
                check_links(ROOT, {"README.md": f"[문서]({target})"})

    def test_preview_preserves_previous_names(self):
        row = self.kb.read("KM-ID")
        draft = (ROOT / row["path"]).read_text().replace("status: reviewed", "status: draft")
        draft = draft.replace(row["version"], "0.13.1").replace("문서-id와-파일-경로.md", "이력변조.md")
        edit = dict(path=row["path"], markdown=draft, expected_version=row["version"])
        with self.assertRaisesRegex(ValueError, "path history"):
            self.kb.call("preview_change", {"changes": [edit], "reason": "경로 이력 변경 거부"})

    def test_draft_with_broken_reference_is_rejected_before_writing(self):
        row = self.kb.read("KM-ID")
        file = ROOT / row["path"]
        before = file.read_text()
        draft = before.replace("status: reviewed", "status: draft").replace(row["version"], "0.13.1")
        edit = dict(path=row["path"], markdown=draft + "\n[잘못된 연결](missing.md)\n",
                    expected_version=row["version"])
        with self.assertRaisesRegex(ValueError, "broken link"):
            self.kb.call("preview_change", {"changes": [edit], "reason": "깨진 링크 확인"})
        self.assertEqual(file.read_text(), before)

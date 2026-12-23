"""Check the complete path from authored Markdown to a proposed change."""
from urllib.parse import unquote
import re
import shutil
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from build import collect, generate, parse
from knowledge import DEFAULT, Knowledge, ROOT
from practice import run


class Editor(unittest.TestCase):
    def test_links_titles_and_frontmatter(self):
        ids = set()
        for p in ROOT.rglob("*.md"):
            if any(part.startswith(".") for part in p.relative_to(ROOT).parts):
                continue
            text = p.read_text()
            node = parse(text, str(p))
            self.assertNotIn(node["id"], ids)
            ids.add(node["id"])
            self.assertEqual(text.count("```") % 2, 0, p)
            for link in re.findall(r"\]\(([^)\n]+)\)", text):
                if link.startswith("https://"):
                    continue
                path, _, anchor = link.partition("#")
                target = p.parent / unquote(path) if path else p
                self.assertTrue(target.exists(), (p, link))
                if anchor:
                    names = re.findall("^#+ (.*)$", target.read_text(), re.M)
                    self.assertIn(anchor, [re.sub(r"[^\w\s-]", "", s.lower()).strip().replace(" ", "-")
                                           for s in names], (p, link))

    def test_demo_stays_out_of_live_search(self):
        packet, gap = run()
        self.assertEqual([f["action"] for f in packet["comparison"]["findings"]],
                         ["reuse_candidate", "inspect_candidates", "check_scope", "check_value"])
        self.assertEqual(gap["missing_decisions"], ["allow-renewal"])
        self.assertNotIn("DEMO-LOAN", Knowledge().nodes)

    def test_preflight_new_decision_then_preview(self):
        k = Knowledge("design")
        fields = dict(id="KM-RENAME", decision="rename-reference", topic="identification",
                      title="이름을 바꿀 때 ID를 유지할 조건", inputs=["원본", "수정안"],
                      rule="인용하는 의미가 같으면 ID를 유지한다.", exception="대상의 범위를 넓히면 재검토한다.",
                      hold="이전 정의가 없으면 원본을 먼저 찾는다.", basis=["KM-ID", "KM-IDENTITY"])
        draft = k.call("draft_criterion", fields)
        self.assertEqual(draft["action"], "review_draft")
        change = {"path": DEFAULT + "/L3/identification/명칭 변경과 ID 유지.md", "markdown": draft["markdown"]}
        result = k.call("preview_change", {"changes": [change], "reason": "ID 변경 판단"})
        self.assertFalse(result["written"])
        self.assertFalse(k.assess_task(decisions=[fields["decision"]])["ready"])
        old = k.call("draft_criterion", dict(fields, decision="match-claim"))
        self.assertEqual(old["ids"], ["KM-MATCH"])
        gap = k.call("draft_criterion", dict(fields, basis=["MISSING-FACT"]))
        self.assertEqual(gap["action"], "needs_evidence")
        with self.assertRaises(ValueError):
            Knowledge("register").call("draft_criterion", fields)

    def test_add_domain_with_one_fact_only(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "types", root / "types")
            source = root / "publishing/sources"
            source.mkdir(parents=True)
            (source / "출판 규약.md").write_text(
                "---\nid: TEST-BOOK\ntype: source\norigin: synthetic\nstatus: reviewed\n"
                "version: 1.0.0\nupdated: '2026-12-23'\n---\n\n# 실습 규약\n\n판본마다 번호를 부여한다.\n")
            types = root / "types/publishing"
            types.mkdir()
            template = (root / "types/README.md").read_text().split("```markdown\n")[1].split("```")[0]
            (types / "edition.md").write_text(template)
            folder = root / "publishing/L1/editions"
            folder.mkdir(parents=True)
            p = folder / "책의 판본.md"
            p.write_text("---\nid: TEST-EDITION\ntype: edition\nlevel: L1\ndomain: publishing\n"
                         "origin: synthetic\ntopic: editions\nedition_code: A\nlanguage: ko\n"
                         "source_ids: [TEST-BOOK]\nstatus: reviewed\nversion: 1.0.0\nupdated: '2026-12-23'\n"
                         "---\n\n# 책의 판본\n\n예시 판본 번호는 A다.\n")
            catalog = collect(root)
            kb = Knowledge(domain="publishing", catalog=catalog, root=root)
            self.assertEqual(kb.search(topic="editions")["results"][0]["id"], "TEST-EDITION")
            self.assertIn("publishing/INDEX.md", generate(root))
            self.assertFalse(kb.tasks)
            p.write_text(p.read_text().replace("edition_code: A\n", ""))
            with self.assertRaisesRegex(ValueError, "edition_code"):
                collect(root)


if __name__ == "__main__":
    unittest.main()

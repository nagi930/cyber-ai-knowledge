"""Keep knowledge-management decisions reusable and work on one selected domain."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import yaml

from build import collect, generate, parse
from knowledge import DEFAULT, Knowledge, ROOT, TASKS

# Reuse the same words in unrelated synthetic fields. These fixtures never go into the live catalog.
DOMAINS = {
    "learning": ("COURSE", "필수 과정 이수"),
    "production": ("BATCH", "검사 항목 적합"),
    "analytics": ("REPORT", "원천 대조 완료"),
}


def add_domain(root, name, code, value):
    source_id = "SRC-" + code
    claim = dict(subject="검토 대상", property="완료 조건", scope="기본 절차", value=value,
                 source_ids=[source_id])
    meta = dict(origin="synthetic", version="1.0.0", updated="2026-12-23", status="reviewed")
    source = dict(meta, type="source", id=source_id)
    fact = dict(meta, type="knowledge", domain=name, level="L1", topic="completion", id=code,
                source_ids=[source_id], claims=[claim])
    for path, row in [("sources/분야 원문.md", source), ("L1/completion/완료 조건.md", fact)]:
        target = root / name / path
        target.parent.mkdir(parents=True)
        header = yaml.safe_dump(row, allow_unicode=True, sort_keys=False)
        target.write_text(f"---\n{header}---\n\n# 완료 조건\n\n{value}를 확인한다.\n", encoding="utf-8")


class DomainManagement(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name) / "checkout"
        for folder in ("types", DEFAULT, "authoring", "examples", "tests"):
            shutil.copytree(ROOT / folder, cls.root / folder, ignore=shutil.ignore_patterns("__pycache__"))
        for file in [*ROOT.glob("*.py"), *ROOT.glob("*.md")]:
            shutil.copy2(file, cls.root / file.name)
        for name, (code, value) in DOMAINS.items():
            add_domain(cls.root, name, code, value)
        for path, body in generate(cls.root).items():
            (cls.root / path).write_text(body)
        cls.data = collect(cls.root)

    def work(self, task, name):
        return Knowledge(task, root=self.root, catalog=self.data, target_domain=name)

    def test_same_management_rule_with_different_local_meanings(self):
        for name, (code, value) in DOMAINS.items():
            with self.subTest(domain=name):
                kb = self.work("register", name)
                self.assertFalse(kb.tasks)  # A local L4 or L3 is not required to manage a fact.
                start = kb.start()
                self.assertEqual((start["task_domain"], start["target_domain"]), (DEFAULT, name))
                self.assertEqual(start["readiness"]["criteria"]["match-claim"], "KM-MATCH")
                self.assertEqual(kb.call("read_knowledge", {"id": "KM-MATCH"})["domain"], DEFAULT)
                claim = kb.read(code)["claims"][0]
                packet = kb.prefetch(query="완료 조건", id=code, claims=[claim])
                self.assertEqual(packet["tools"], [])
                self.assertEqual([r["id"] for r in packet["candidates"]], [code])
                self.assertEqual({r["domain"] for r in packet["route"]["nodes"]}, {DEFAULT})
                self.assertEqual({r["domain"] for r in packet["target"]["sources"]}, {name})
                self.assertIn(value, packet["target"]["sources"][0]["content"])
                self.assertEqual(packet["comparison"], kb.call("compare_claims", {"claims": [claim]}))
                hit = packet["comparison"]["findings"][0]
                self.assertEqual((hit["action"], hit["matches"][0]["id"]), ("reuse_candidate", code))
                changed = dict(claim, value="다른 결론")
                result = kb.call("compare_claims", {"claims": [changed]})["findings"][0]
                self.assertEqual(result["action"], "check_value")
                self.assertEqual([h["id"] for h in result["matches"]], [code])

    def test_domain_policy_never_falls_back_to_management(self):
        kb = self.work("design", "production")
        self.assertTrue(kb.call("assess_task", {})["ready"])
        state = kb.call("assess_task", {"decisions": ["match-claim"], "basis": ["KM-CLAIM"]})
        self.assertFalse(state["ready"])
        self.assertEqual(state["missing_decisions"], ["match-claim"])
        self.assertEqual(state["blocked"], ["KM-CLAIM"])
        draft = dict(decision="check-completion", topic="completion", id="BATCH-RULE",
                     title="완료 조건 확인", inputs=["분야 원문"], basis=["BATCH"],
                     rule="원문에 정한 항목이 적합한지 확인한다.", exception="일부 항목만 확인했다면 확정할 수 없다.",
                     hold="결과가 없으면 확인을 요청한다.", result="확인한 항목과 누락을 기록한다.")
        self.assertEqual(kb.call("draft_criterion", dict(draft, basis=["KM-ID"]))["action"], "needs_evidence")
        with self.assertRaisesRegex(ValueError, "new ID"):
            kb.call("draft_criterion", dict(draft, id="COURSE"))
        proposal = kb.call("draft_criterion", draft)
        md = proposal["markdown"]
        self.assertIn("## 판단 결과", md)
        self.assertEqual(parse(md, "draft.md")["domain"], "production")
        path = "production/L3/completion/완료 조건 확인.md"
        args = dict(reason="구조 확인", changes=[dict(path=path, markdown=md)])
        self.assertFalse(kb.call("preview_change", args)["written"])
        self.assertFalse((self.root / path).exists())
        for other in ("analytics", DEFAULT):
            with self.assertRaises(ValueError):
                self.work("design", other).call("preview_change", args)

    def test_unrelated_domains_and_privilege_override_denied(self):
        kb = self.work("review", "analytics")
        for tool, args in [("read_knowledge", {"id": "COURSE"}), ("read_source", {"id": "SRC-BATCH"}),
                           ("trace_basis", {"id": "COURSE"}), ("impact", {"id": "BATCH"}),
                           ("preview_change", {}), ("search_knowledge", {"target_domain": "learning"})]:
            with self.subTest(tool=tool), self.assertRaises(ValueError):
                kb.call(tool, args)
        with self.assertRaises(ValueError):
            kb.prefetch(id="KM-MATCH")
        with self.assertRaisesRegex(ValueError, "unknown domain"):
            self.work("revise", "unknown")
        local = kb.read("REPORT")["path"]
        before = (self.root / local).read_text()
        with self.assertRaisesRegex(ValueError, "source outside domain"):
            collect(self.root, {local: before.replace("SRC-REPORT", "SRC-BATCH")})

    def test_all_runners_on_external_target(self):
        for task, folder in TASKS.items():
            program = self.root / DEFAULT / "L4" / folder / "scripts/run.py"
            packet = subprocess.check_output([sys.executable, "-B", str(program), "--target-domain",
                                              "learning", "prefetch", '{"id":"COURSE"}'], text=True)
            self.assertEqual(json.loads(packet), self.work(task, "learning").prefetch(id="COURSE"))


    def test_worker_assessment_keeps_missing_target_rules_visible(self):
        kb = self.work("design", "learning")
        query = {"decisions": ["match-claim"], "basis": ["COURSE"]}
        packet = kb.prefetch(**query)
        self.assertTrue(packet["readiness"]["ready"])
        self.assertFalse(packet["assessment"]["ready"])
        self.assertEqual(packet["assessment"]["missing_decisions"], ["match-claim"])
        self.assertEqual(packet["assessment"], kb.call("assess_task", query))
        script = self.root / kb.start()["runner"]
        result = subprocess.check_output([sys.executable, "-B", str(script), "--target-domain",
                                          "learning", "prefetch", json.dumps(query)], text=True)
        self.assertEqual(json.loads(result), packet)

    def test_blocked_common_rule_stops_target_session(self):
        from copy import deepcopy
        data = deepcopy(self.data)
        data["nodes"]["KM-RECHECK"]["status"] = "draft"
        for task in TASKS:
            kb = Knowledge(task, catalog=data, target_domain="learning")
            self.assertTrue(kb.assess_task(basis=["COURSE"])["ready"])
            self.assertFalse(kb.start()["readiness"]["ready"])
            self.assertEqual(kb.start()["system"], "")
            self.assertEqual(kb.start()["tools"], [])
            self.assertEqual(kb.prefetch(id="COURSE")["retrieval"], "needs_review")
            with self.assertRaisesRegex(ValueError, "task not ready"):
                kb.call("search_knowledge", {"query": "완료 조건"})


class CommonGuidance(unittest.TestCase):
    def test_every_prompt_connects_declared_decisions_and_tools(self):
        for task in TASKS:
            kb = Knowledge(task)
            start = kb.start()
            with self.subTest(task=task):
                for heading in ("입력과 범위", "판단 순서", "보류와 재개", "결과", "실행 방법"):
                    self.assertRegex(start["system"], rf"(?m)^## {heading}\s*\n(?!#)\S")
                self.assertIn(start["id"], start["system"])
                for decision, key in start["readiness"]["criteria"].items():
                    self.assertIn("`" + decision + "`", start["system"])
                    self.assertIn(kb.read(key)["title"], start["system"])
                for tool in start["tools"]:
                    self.assertIn("`" + tool["name"] + "`", start["system"])
                self.assertNotIn("**예시**", start["system"])

    def test_common_criteria_describe_outcomes_and_hold_conditions(self):
        kb = Knowledge()
        for row in kb.nodes.values():
            if row.get("level") != "L3":
                continue
            with self.subTest(id=row["id"]):
                for section in ("판단 기준", "반례", "보류와 재검토", "판단 결과"):
                    self.assertRegex(row["content"], rf"(?m)^## {section}\s*\n(?!#)\S")
                self.assertTrue(row["inputs"])

    def test_walkthrough_does_not_enter_live_management_context(self):
        # Regression for the old walkthrough, not a blacklist for other domains.
        demo = re.compile(r"도서 대출|대출 기간|일반 회원|반납일|연장 횟수|빌린 책|다음 달부터 21일|연체료|교직원")
        for task in TASKS:
            kb = Knowledge(task)
            self.assertNotRegex(json.dumps(kb.prefetch(), ensure_ascii=False), demo)
        for query in ["대출", "반납일", "일반 회원", "연장 횟수"]:
            self.assertEqual(Knowledge().search(query=query)["results"], [])

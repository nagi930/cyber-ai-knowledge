"""Exercise the actual L4 scripts from outside the checkout."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from build import collect
from knowledge import DEFAULT, Knowledge, ROOT, TASKS


class Runners(unittest.TestCase):
    def invoke(self, task, *args, root=ROOT, stdin=None, fail=False):
        program = root / DEFAULT / "L4" / TASKS[task] / "scripts/run.py"
        with TemporaryDirectory() as tmp:
            result = subprocess.run([sys.executable, "-B", str(program), *args], cwd=tmp,
                                    input=stdin, capture_output=True, text=True, timeout=15)
        self.assertNotIn("Traceback", result.stderr)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(result.stdout)
            return result.stderr
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_start_and_prefetch_match_api_for_each_task(self):
        for task in TASKS:
            with self.subTest(task=task):
                kb = Knowledge(task)
                first = self.invoke(task, "start")
                self.assertEqual(first, kb.start())
                self.assertTrue((ROOT / first["runner"]).is_file())
                params = {"id": "KM-ID", "query": "검토이력"}
                packet = self.invoke(task, "prefetch", "-", stdin=json.dumps(params))
                self.assertEqual(packet, kb.prefetch(**params))
                self.assertEqual(packet["tools"], [])

    def test_task_commands_match_declared_tools(self):
        claim = Knowledge().read("KM-ID")["claims"][0]
        for task, command, tool, args in [
                ("register", "compare", "compare_claims", {"claims": [claim]}),
                ("revise", "impact", "impact", {"id": "KM-ID"}),
                ("review", "trace", "trace_basis", {"id": "KM-MATCH"}),
                ("design", "assess", "assess_task", {"decisions": ["match-claim", "allow-renewal"]})]:
            with self.subTest(task=task):
                actual = self.invoke(task, command, json.dumps(args))
                self.assertEqual(actual, Knowledge(task).call(tool, args))
        hits = self.invoke("review", "call", "search_knowledge", '{"query":"문서ID"}')
        self.assertEqual(hits["results"][0]["id"], "KM-ID")

    def test_wrong_role_or_invalid_input_is_rejected(self):
        for args in [("call", "preview_change", "{}"), ("call", "draft_criterion", "{}"),
                     ("call", "write_file", "{}"), ("start", "--task", "design"),
                     ("trace", '{"id":"KM-ID","task":"design"}'), ("trace", "[]"),
                     ("prefetch", '{"task":"register"}'), ("prefetch", '{"claims":"invalid"}'),
                     ("call", "search_knowledge", "{")]:
            with self.subTest(args=args):
                self.invoke("review", *args, fail=True)

    def test_missing_runner_and_wrong_declaration_fail_validation(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__", ".venv", Path(tmp).name))
            kb = Knowledge("review", root=root)
            row = kb.entry
            p = root / row["path"]
            with self.assertRaisesRegex(ValueError, "invalid task runner"):
                collect(root, {row["path"]: p.read_text().replace("runner: scripts/run.py", "runner: ../run.py")})
            (root / kb.start()["runner"]).unlink()
            with self.assertRaisesRegex(ValueError, "missing or invalid runner"):
                collect(root)

    def test_unready_task_returns_no_prompt_or_tools_and_blocks_calls(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__", ".venv", Path(tmp).name))
            file = root / "catalog.json"
            data = json.loads(file.read_text())
            data["nodes"]["KM-MATCH"]["status"] = "draft"
            file.write_text(json.dumps(data))
            first = self.invoke("register", "start", root=root)
            self.assertFalse(first["readiness"]["ready"])
            self.assertEqual((first["system"], first["tools"]), ("", []))
            packet = self.invoke("register", "prefetch", root=root)
            self.assertEqual(packet["retrieval"], "needs_review")
            error = self.invoke("register", "call", "search_knowledge", "{}", root=root, fail=True)
            self.assertIn("task not ready", error)

"""Run the five historical edits on independent, disposable copies of the offline examples."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
# A rejection must have the intended cause, not just a failed subprocess.
MUTATIONS = (
    ("P1", "incidents/WAF-024.md", "    field: body.selection", "    field: body.displayName",
     "match_location_mismatch"),
    ("H1", "incidents/WAF-017.md", "    cve: CVE-2025-55182", "    cve: CVE-2021-44228",
     "registry_cve_mismatch"),
    ("P2", "incidents/WAF-024.md", "    principal_role: reader", "    principal_role: editor",
     "role_permits_submission"),
    ("X1", "incident-review.md", "    verdict: true_positive\n    reason: 격리 기록",
     "    verdict: false_positive\n    reason: 격리 기록", "verdict_basis_mismatch"),
    ("P4", "incidents/WAF-024.md", "        capture_id: WAF-OTHER\n        request_id: req-b24",
     "        capture_id: WAF-024\n        request_id: req-other", "conflict_fields_mismatch"),
)


def run(root, *args):
    return subprocess.run([sys.executable, "-B", *args], cwd=root, capture_output=True, text=True)


def verify():
    suite = ("-m", "unittest", "discover", "-s", "tests")
    clean = run(ROOT, *suite)
    if clean.returncode or "skipped=" in clean.stderr:
        raise SystemExit(clean.stderr)
    print("baseline:", clean.stderr.strip().splitlines()[-3], "OK", flush=True)
    failed = []
    for name, file, before, after, code in MUTATIONS:
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            root = Path(temp)
            for folder in ("L1", "L2", "L3", "L4", "sources", "examples", "authoring", "shared", "types", "tests"):
                shutil.copytree(ROOT / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__"))
            for pattern in ("*.md", "*.py", "*.json", "requirements-dev.txt"):
                for path in ROOT.glob(pattern):
                    shutil.copyfile(path, root / path.name)
            target = root / "examples" / file
            data = target.read_text(encoding="utf-8")
            if data.count(before) != 1:
                raise SystemExit(f"{name}: expected exactly one mutation site")
            target.write_text(data.replace(before, after), encoding="utf-8")
            review = run(root, "replay.py", name, "--review")
            tests = run(root, *suite)
            ok = (review.returncode == 2 and review.stderr.strip().endswith(f"{name}: {code}")
                  and tests.returncode == 1 and f"ValueError: {code}" in tests.stderr)
            if not ok:
                failed.append(name)
            print(name, code, "REJECTED" if ok else "NOT VERIFIED",
                  f"(review={review.returncode}, tests={tests.returncode})", flush=True)
    if failed:
        raise SystemExit("unverified: " + ", ".join(failed))


if __name__ == "__main__":
    verify()

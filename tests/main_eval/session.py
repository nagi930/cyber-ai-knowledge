"""Route one new model session through the release's read-only evaluation harness."""
import argparse
import json
from pathlib import Path
import sys

from harness import CASES, PLAN, HERE, invoke, prepare, session

ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))


def run(key, output, view):
    entry = PLAN[key]
    case, mode = CASES[entry["case"]], entry["mode"]
    if output.resolve().is_relative_to(ROOT):
        raise ValueError("저장소 밖의 새 로그 파일을 지정하세요.")
    with session(ROOT, case, view) as kb, output.open("x", encoding="utf-8") as f:
        def save(event, show=False):
            line = json.dumps(event, ensure_ascii=False)
            print(line, file=f, flush=True)
            if show:
                print(line, flush=True)
        save({"initial": prepare(kb, case, mode)}, True)
        for line in sys.stdin:
            try:
                request = json.loads(line)
                if isinstance(request, dict) and set(request) == {"final"}:
                    if not isinstance(request["final"], str) or not request["final"].strip():
                        raise ValueError("empty final answer")
                    save(request)
                    return
                save({"request": request})
                save({"response": invoke(kb, mode, request)}, True)
            except (TypeError, KeyError, ValueError) as exc:
                save({"error": str(exc)}, True)
        save({"incomplete": True})


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("key", metavar="001-144", choices=PLAN)
    cli.add_argument("--log", type=Path, required=True)
    cli.add_argument("--view", choices=("full", "compact"), default="compact")
    options = cli.parse_args()
    try:
        run(options.key, options.log, options.view)
    except (ValueError, OSError) as exc:
        cli.error(str(exc))

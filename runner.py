"""Run one L4 entry point with the same tools and catalog as the Python API."""
import argparse
import json
from pathlib import Path
import sys

from agent import LIST, check_args, schema, TEXT, TOOLS
from knowledge import Knowledge
from taxonomy import check

PREFETCH = schema("사전 조회", query=TEXT, topic=TEXT, id=TEXT, impact_id=TEXT, source_ids=LIST,
                  claim_input=TOOLS["claim_material"]["parameters"],
                  **TOOLS["assess_task"]["parameters"]["properties"],
                  claims=TOOLS["compare_claims"]["parameters"]["properties"]["claims"])["parameters"]


def execute(script, entry_id, shortcut, tool, args):
    path = Path(script).resolve()
    folder = path.parents[1]
    kb = Knowledge(task=folder.name, domain=folder.parents[1].name, root=path.parents[4],
                   target_domain=args.target_domain, view=args.view)
    check(kb.entry and kb.entry["id"] == entry_id, "wrong task for this runner")
    check(path == kb.root / kb.start()["runner"], "runner path mismatch")
    check(tool in kb.tools, "shortcut uses an unavailable tool")
    if args.command != "start":
        raw = args.json
        params = json.load(sys.stdin) if raw == "-" else json.loads(raw)
        check(isinstance(params, dict), "expected a JSON object")
    baseline = getattr(args,"baseline",None)
    if args.command in ("start","prefetch"):
        if args.command=="start":
            packet = kb.start()
        else:
            check_args(PREFETCH, params)
            packet = kb.prefetch(**params)
        if baseline is not None:
            from preservation import review_packet
            record = json.loads(baseline.read_text(encoding="utf-8"))
            return review_packet(kb,packet,record)
        return packet
    check(baseline is None,"baseline is only for start or prefetch")
    check(kb.assess_task()["ready"], "task not ready")
    return kb.call(tool if args.command == shortcut else args.tool, params)


def run(script, entry_id, shortcut, tool):
    parser = argparse.ArgumentParser(description=f"{entry_id} 업무에 허용된 도구를 실행합니다.")
    parser.add_argument("--target-domain", help="지식관리 도구로 검토할 분야")
    parser.add_argument("--view", choices=["full", "compact"], default="full", help="공통 근거와 검색 결과의 표시 범위")
    if entry_id=="KM-REVIEW":
        parser.add_argument("--baseline", type=Path, help="호스트가 보관한 변경 전 기록")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("start", help="첫 지시문, 업무 준비 상태와 허용 도구 확인")
    for name, desc in [("call", "도구 호출"), ("prefetch", "판단에 필요한 자료 사전 조회"),
                       (shortcut, TOOLS[tool]["description"])]:
        sub = commands.add_parser(name, help=desc)
        if name == "call":
            sub.add_argument("tool", help="start에서 확인한 도구 이름")
        sub.add_argument("json", nargs="?", default="{}", help="JSON 객체 또는 표준 입력을 읽을 -")
    try:
        result = execute(script, entry_id, shortcut, tool, parser.parse_args())
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, TypeError, KeyError, ImportError) as exc:
        parser.error(str(exc))

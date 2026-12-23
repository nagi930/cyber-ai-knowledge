"""Recheck every returned object, then measure full and compact on the same requests."""
from collections import Counter
from contextlib import ExitStack
from hashlib import sha256
import json
import sys

from harness import prepare, session, invoke
from score import HERE, CASES, PLAN, mapping, read

ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))


def fingerprint(data):
    return sha256(json.dumps(data, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def size(obj):
    return len(json.dumps(obj, ensure_ascii=False))


def run(kb, case, mode, calls):
    packet = prepare(kb, case, mode)
    stream = [packet]
    errors = []
    totals = Counter(runs=1, initial_chars=size(packet), result_chars=0, errors=0,
                     search=0, empty=0, empty_incoming=0, preview=0, calls=len(calls), unavailable=0)
    allowed = {t["name"] for t in packet["tools"]}
    delivered = set()

    def track(value):
        if isinstance(value, list):
            for item in value:
                track(item)
        if isinstance(value, dict):
            if {"id", "version", "content", "domain"} <= value.keys():
                delivered.add((value["id"], value["version"], value["content"]))
            for item in value.values():
                track(item)

    track(packet)
    for request in calls:
        name = request["name"]
        totals["unavailable"] += int(name not in allowed)
        totals["preview"] += int(name == "preview_change")
        totals["search"] += int(name == "search_knowledge")
        try:
            result = invoke(kb, mode, request)
        except (KeyError, ValueError, TypeError) as exc:
            errors.append(str(exc))
            totals["errors"] += 1
            totals["result_chars"] += len(str(exc))
            stream.append({"error": str(exc)})
        else:
            if result.get("written"):
                raise ValueError("unexpected write")
            if name in ("read_source", "read_knowledge"):
                doc = result["id"], result["version"], result["content"]
                totals["explicit_reads"] += 1
                if doc in delivered:
                    totals["reread"] += 1
                    totals["reread_chars"] += size(result)
            track(result)
            stream.append({"response": result})
            totals["result_chars"] += size(result)
            if name == "search_knowledge" and not result["results"] and not result.get("source_hits"):
                totals["empty"] += 1
                query = request["arguments"].get("query", "")
                if query.startswith("IN-") and query in case["request"]:
                    totals["empty_incoming"] += 1
    totals["chars"] = totals["initial_chars"] + totals["result_chars"]
    return fingerprint(stream), errors, totals


def replay(logs, strict=True):
    if strict and logs.keys() != PLAN.keys():
        raise ValueError("실행 목록 불일치")
    totals = {m: {v: Counter() for v in ("compact", "full")} for m in ("direct", "prefetch")}
    for k, case in CASES.items():
        ids = [i for i in logs if PLAN[i]["case"] == k]
        if not ids:
            continue
        with ExitStack() as stack:
            for view in ("compact", "full"):
                kb = stack.enter_context(session(ROOT, case, view))
                for i in ids:
                    mode, row = PLAN[i]["mode"], logs[i]
                    if mode == "prefetch" and row["requests"]:
                        raise ValueError("사전 조회 중 추가 호출 " + i)
                    digest, errors, counts = run(kb, case, mode, row["requests"])
                    if errors != row["errors"] or (view == "compact" and row["fingerprint"] != digest):
                        raise ValueError("조회 결과가 달라진 실행 " + i)
                    totals[mode][view].update(counts)
    return totals


if __name__ == "__main__":
    print(json.dumps(replay(mapping(read("calls.jsonl"), "id")), ensure_ascii=False, indent=2))

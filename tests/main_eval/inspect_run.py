"""Reconstruct one recorded observation, including the actual inputs and tool results."""
import argparse
import json

from replay import CASES, ROOT, invoke, prepare, session, fingerprint
from score import mapping, read


def inspect(key):
    row = mapping(read("results.jsonl"), "id")[key]
    log = mapping(read("calls.jsonl"), "id")[key]
    c, mode = CASES[row["case"]], row["mode"]
    with session(ROOT, c) as kb:
        initial = prepare(kb, c, mode)
        stream = [initial]
        events = []
        for request in log["requests"]:
            try:
                event = {"response": invoke(kb, mode, request)}
            except (KeyError, ValueError, TypeError) as exc:
                event = {"error": str(exc)}
            events.append({"request": request, **event})
            stream.append(event)
        if fingerprint(stream) != log["fingerprint"]:
            raise ValueError("기록과 다른 실행 결과")
    return {"initial": initial, "calls": events, "result": row}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", type=int, choices=range(1,145), metavar="1-144")
    print(json.dumps(inspect(f"{parser.parse_args().id:03}"), ensure_ascii=False, indent=2))

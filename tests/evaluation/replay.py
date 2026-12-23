"""Recreate inputs, calls and metrics offline. Does not run or grade a model."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

from score import CASES, METRICS, read
from harness import invoke, prepare, session


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def replay(repo):
    sys.path.insert(0, str(repo))
    from build import VERSION
    calls = read("calls.jsonl")
    responses = read("responses.jsonl")
    ids = {row["key"]: row for row in calls}
    assert len(ids) == len(calls) == len(responses)
    assert set(ids) == {r["key"] for r in responses}
    totals = Counter()
    for record in responses:
        if record["version"] != VERSION:
            continue
        trial = ids[record["key"]]
        case, mode = CASES[record["case"]], record["mode"]
        stats = Counter()
        with session(repo, case) as kb:
            packet = prepare(kb, case, mode)
            stream = [packet]
            allowed = {t["name"] for t in packet["tools"]}
            for request in trial["requests"]:
                name = request["name"]
                assert name in allowed and mode == "direct"
                stats["calls"] += 1
                stats["preview"] += int(name == "preview_change")
                stats["search"] += int(name == "search_knowledge")
                try:
                    result = invoke(kb, mode, request)
                except (KeyError, ValueError, TypeError) as exc:
                    stream.append({"error": str(exc)})
                    stats["errors"] += 1
                else:
                    assert not result.get("written")
                    stream.append({"response": result})
                    if name == "search_knowledge" and not result["results"]:
                        stats["empty_results"] += 1
                        stats["empty_both"] += int(not result.get("source_hits"))
            def size(x):
                return len(json.dumps(x, ensure_ascii=False))
            assert size(packet) == record["initial_chars"]
            assert sum(size(e["response"]) if "response" in e else len(e["error"])
                       for e in stream[1:]) == record["result_chars"]
            assert fingerprint(stream) == trial["result_digest"], record["key"]
            assert all(stats[k] == record[k] for k in METRICS), record["key"]
            assert dict(Counter(r["name"] for r in trial["requests"])) == record["tools"]
            totals.update(stats)
            totals["runs"] += 1
    assert totals["runs"], "Use the evaluated repository version."
    print(VERSION, dict(totals))


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    replay(parser.parse_args().repo.resolve())

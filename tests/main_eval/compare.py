"""Measure observed runs for the unchanged requests shared with 0.15.0."""
from statistics import mean
import json

from replay import run, session, ROOT
from score import CASES, HERE, read, mapping


def previous(name):
    f = HERE.parent/"evaluation"/name
    return list(map(json.loads, f.read_text(encoding="utf-8").splitlines()))


def unchanged():
    older = {i["case"]:i for i in previous("inputs.jsonl")}
    paired = {}
    for k, case in CASES.items():
        orig = "07S"+k[-1] if k.startswith("07") else k
        if orig not in older:
            continue
        before = older[orig]
        worker = dict(before["worker"])
        if "impact_id" in before:
            worker.update(impact_id=before["impact_id"])
        if "document" in before:
            worker.update(source_ids=[before["document"]["id"]])
        if worker != case["worker"] or any(before.get(f) != case.get(f) for f in
                ("task","domain","request","document","rule_status")):
            raise ValueError("서로 다른 입력 " + k)
        paired[orig] = k
    if len(paired) != 8:
        raise ValueError("공통 문항 확인")
    return paired


def measure():
    paired = unchanged()
    old = [r for r in previous("responses.jsonl") if r["version"] == "0.15.0" and r["case"] in paired]
    new = [r for r in read("results.jsonl") if r["case"] in paired.values()]
    calls = mapping(read("calls.jsonl"), "id")
    if (len(old),len(new)) != (16,48):
        raise ValueError("누락된 응답")
    data = []
    for mode in ("direct","prefetch"):
        for version,rows in (("0.15.0",old),("0.16.0",new)):
            subset = [r for r in rows if r["mode"] == mode]
            if version == "0.15.0":
                stats = [dict(chars=r["initial_chars"]+r["result_chars"],calls=r["calls"]) for r in subset]
            else:
                stats = []
                for r in subset:
                    case = CASES[r["case"]]
                    with session(ROOT,case) as kb:
                        stats.append(run(kb,case,mode,calls[r["id"]]["requests"])[-1])
            data.append(dict(mode=mode,version=version,n=len(stats),
                             chars_mean=round(mean(s["chars"] for s in stats),1),
                             calls_mean=round(mean(s["calls"] for s in stats),2)))
    return data


if __name__=="__main__":
    print(json.dumps(measure(), ensure_ascii=False, indent=2))

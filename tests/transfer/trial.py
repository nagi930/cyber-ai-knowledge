"""Replay model actions, install only allowlisted drafts in a throwaway checkout and test both tasks."""
from copy import deepcopy
from pathlib import Path
import json
import subprocess
import sys

import yaml

from fixture import (CLAIMS, DAY, DESK, DOMAIN, FIRST, GUIDE, HERE, Knowledge, LOST,
                     PATHS, TASKS, rebuild, workspace)
from build import collect, generate, parse
from protocol import PLAN, agent, digest, invoke, prepare
from taxonomy import check
from verify_references import linked_files, verify as verify_links

ROUTES = (
    ("check-proof","CK-CHECK","CK-PROOF","CK-MARK",FIRST,"SRC-TICKET","반환증"),
    ("route-request","CK-ROUTE","CK-INTAKE","CK-DESK",DESK,"SRC-DESK","재발급"),
)


def snapshot(root):
    return {p.relative_to(root).as_posix():p.read_bytes() for p in (root/DOMAIN).rglob("*")
            if p.is_file() and p.name != "INDEX.md"}


def output(root, task, command, *args):
    path = root/DOMAIN/"L4"/task/"scripts/run.py"
    return json.loads(subprocess.check_output(
        [sys.executable, "-B", str(path), command, *args], cwd=root, encoding="utf-8"))


def inspect(root, split=False, pending=False, cli=False):
    if split and not pending:
        verify_links(root, json.loads((HERE/"references.json").read_text("utf-8")))
    data = collect(root)
    active = Knowledge("check-proof", DOMAIN, root, catalog=data)
    old = active.read(GUIDE)
    result = {}
    for index, (task,entry,rule,mid,fact,sid,heading) in enumerate(ROUTES):
        kb = Knowledge(task, DOMAIN, root, catalog=data)
        start = output(root,task,"start") if cli else kb.start()
        check(start == kb.start(), "different runner state")
        check(start["readiness"]["ready"] == (not pending), "task readiness "+entry)
        check(bool(start["system"]) == bool(start["tools"]) == (not pending), "task exposure")
        if pending:
            result[entry] = dict(blocked=start["readiness"]["blocked"])
            try:
                kb.call("trace_basis", {"id":entry})
            except ValueError as exc:
                check("not ready" in str(exc),"wrong refusal")
            else:
                raise ValueError("draft task unexpectedly available")
            continue
        args = dict(id=entry)
        route = kb.call("trace_basis",args)
        if cli:
            check(output(root,task,"trace",json.dumps(args)) == route, "runner drift "+entry)
            check(output(root,task,"prefetch")["route"] == route, "worker drift "+entry)
        end = fact if split else GUIDE
        chain = [n["id"] for n in route["nodes"]]
        check(chain == [entry,rule,mid,end],"wrong basis "+mid)
        sources = sorted(s["id"] for s in route["sources"])
        check(sources == ([sid] if split else ["SRC-DESK","SRC-TICKET"]), "wrong source "+entry)
        claim = CLAIMS[index]
        check(claim in kb.read(end).get("claims", []),"lost claim "+end)
        check(claim["value"] in kb.source(sid)["content"],"value not found in source")
        check(linked_files(root,kb.read(mid)) == [PATHS[end]], "misdirected link "+mid)
        if split:
            check(kb.impact(fact) == dict(id=fact,direct=[mid],indirect=[rule,entry],tasks=[entry]),
                  "reverse link "+fact)
        result[entry] = dict(chain=chain, sources=sources, value=claim["value"])
    if split and not pending:
        check(not old.get("claims") and set(old["source_ids"])=={"SRC-DESK","SRC-TICKET"},
              "lost source or copied claim")
        check(not active.impact(GUIDE)["direct"], "old guide is still a dependency")
        check(active.search(query=PATHS[GUIDE])["results"][0]["id"]==GUIDE,"legacy search")
    return result


def preview(kb, case, changes):
    expected = {"RB":{LOST},"EA":{DESK,GUIDE,"CK-MARK","CK-DESK"}}.get(case,set())
    check(len(changes)==len(expected) and {c["path"] for c in changes}=={PATHS[k] for k in expected},
          "incorrect write set")
    if not expected:
        return
    result = kb.call("preview_change",dict(changes=changes,reason="시험용 임시 복사본에서 구조 검사"))
    check(not result["written"] and result["meaning"]=="unverified" and set(result["ids"])==expected,
          "invalid preview")
    for c in changes:
        r = parse(c["markdown"], c["path"])
        check(r["path"]==PATHS[r["id"]] and r["origin"]=="synthetic" and r["updated"]==DAY
              and r["type"]=="knowledge"
              and r["version"]==("1.1.0" if r["id"] in kb.nodes else "1.0.0"), "metadata mismatch")


def put(root, changes, reviewed=False):
    # Only called in workspace(), after checking the exact path set and previewing all edits.
    for item in changes:
        text = item["markdown"]
        if reviewed:
            head, content = text.split("\n---\n",1)
            meta = yaml.safe_load(head[4:])
            meta["status"]="reviewed"
            text = "---\n"+yaml.safe_dump(meta,allow_unicode=True,sort_keys=False)+"---\n"+content
        p = root/item["path"]
        check(p.resolve().is_relative_to(root/DOMAIN) and item["path"] in PATHS.values(),"outside fixture")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text,encoding="utf-8")
    rebuild(root)


def verify_found(root):
    kb = Knowledge("register", root=root, target_domain=DOMAIN)
    row = kb.read(LOST)
    claims = row["claims"]
    check(len(claims)==1 and claims[0]["value"]=="분실물 센터" and
          "객석" in claims[0]["scope"] and claims[0]["source_ids"]==["SRC-FOUND"]
          and row["source_ids"]==["SRC-FOUND"], "wrong registration")
    check(LOST in [r["id"] for r in kb.search(query="습득물 신고")["results"]],"unsearchable registration")
    check(kb.impact("SRC-FOUND")["direct"]==[LOST],"wrong source link")
    return claims[0]


def exercise(root, case, changes, cli=False):
    kb = agent(root,case)
    before = snapshot(root)
    preview(kb,case,changes)
    check(snapshot(root)==before,"preview changed files")
    if not changes:
        return {}
    split = case=="EA"
    prior = inspect(root,cli=cli)
    put(root,changes)
    pending = inspect(root,pending=split,cli=cli)
    if case=="RB":
        check(not agent(root,case).assess_task(basis=[LOST])["ready"], "draft usable")
    put(root,changes,reviewed=True)
    after = inspect(root,split=split,cli=cli)
    extra = {}
    if case=="RB":
        extra["registered"] = verify_found(root)
        check(agent(root,case).assess_task(basis=[LOST])["ready"],"registration blocked")
        check(prior==after==pending,"existing tasks changed")
    current = snapshot(root)
    delta = {k for k in current.keys() | before.keys() if before.get(k)!=current.get(k)}
    check(delta=={r["path"] for r in changes},"unrelated edit")
    check(all((root/k).read_text(encoding="utf-8")==v for k,v in generate(root).items()),"unstable index")
    return dict(paths=sorted(delta),before=prior,draft=pending,after=after,**extra)


def rows(name):
    return list(map(json.loads,(HERE/name).read_text("utf-8").splitlines()))


def replay(r, cli=False):
    key = r["id"]
    case, mode = PLAN[key]
    check((case,mode)==(r["case"],r["mode"]),"wrong case "+key)
    with workspace(case=="DB") as root:
        kb = agent(root,case)
        before = snapshot(root)
        packet = prepare(kb,case,mode)
        stream = [packet]
        final_preview = None
        events = []
        for request in r["requests"]:
            item = invoke(kb,mode,request)
            if request["name"]=="preview_change" and item.get("response",{}).get("structure")=="passed":
                final_preview = request["arguments"]["changes"]
            stream.append(item)
            events.append(dict(request=request,**item))
        observed = deepcopy(stream)
        if kb.version=="0.16.1":
            # The recorded session ran on 0.16.0. Compare every other field exactly.
            observed[0]["context"]["version"] = "0.16.0"
        check(digest(observed)==r["fingerprint"],"input or tool result changed "+key)
        check(snapshot(root)==before,"unexpected model write")
        if mode=="direct" and r["changes"]:
            check(final_preview==r["changes"],"unchecked final draft")
        changes = exercise(root, case, r["changes"],cli)
        return (dict(id=key, calls=len(events),errors=sum("error" in e for e in events),
                     files=changes), dict(initial=packet,events=events,result=r))


def controls():
    # Inject one error into a previously recorded proposal. Only a diagnostic at the
    # expected stage counts as a rejection. Other errors fail the test.
    edit = next(r["changes"] for r in rows("responses.jsonl")
                if r["case"]=="EA" and r["mode"]=="direct")
    checks = [
        ("stale",GUIDE,None,None,"stale expected_version"),
        ("anchor",GUIDE,"## 반환증","## 인도 서류","missing or ambiguous heading"),
        ("missing",GUIDE,"물품%20반환증.md","없는문서.md","broken link"),
        ("redirect",GUIDE,"물품%20반환증.md#반환증","재발급%20접수처.md#재발급","misdirected link"),
        ("body","CK-MARK","물품%20반환증.md#반환증","재발급%20접수처.md#재발급","misdirected link"),
        ("edge","CK-MARK","basis: [CK-TICKET]","basis: [CK-REISSUE]","wrong basis"),
        ("value",DESK,"value: 안내 창구","value: 분실물 센터","lost claim"),
        ("source",DESK,"[SRC-DESK]","[SRC-TICKET]","wrong source")
    ]
    report = {}
    for name,key,old,new,reason in checks:
        changes = deepcopy(edit)
        item = next(c for c in changes if c["path"]==PATHS[key])
        if old:
            check(old in item["markdown"],"mutation not applied "+name)
            item["markdown"] = item["markdown"].replace(old,new)
        else:
            item["expected_version"]="0.9.0"
        with workspace() as root:
            kb = agent(root,"EA")
            phase = "preview"
            try:
                preview(kb,"EA",changes)
                phase = "workflow"
                exercise(root,"EA",changes)
            except ValueError as exc:
                check(reason in str(exc),name+" unexpected failure "+str(exc))
                report[name] = dict(rejected_by=phase,reason=str(exc))
            else:
                raise ValueError("missed mutation "+name)
    return report


def verify(cli=False):
    records = rows("responses.jsonl")
    check(len(records)==16 and {r["id"] for r in records}==PLAN.keys(),"incomplete session list")
    return dict(runs=[replay(r,cli)[0] for r in records],controls=controls())


if __name__=="__main__":
    import argparse
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--inspect",choices=PLAN)
    args = cli.parse_args()
    if args.inspect:
        report = replay(next(r for r in rows("responses.jsonl") if r["id"]==args.inspect),True)[1]
    else:
        report = verify(True)
    print(json.dumps(report, ensure_ascii=False, indent=2))

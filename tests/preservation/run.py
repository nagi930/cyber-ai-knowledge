"""Replay archived model edits without supplying a reference manifest to the checker."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"transfer"))
from fixture import DOMAIN, GUIDE, DESK, PATHS, workspace, rebuild
from knowledge import Knowledge, TASKS
from protocol import PLAN, agent, prepare, invoke
from preservation import verify
from taxonomy import check

# These mutations are applied to a copy. No expected destination is passed to
# preservation_plan, preview_change, capture or check.
FAULTS = [
    ("stale", GUIDE, None, None, "stale expected_version"),
    ("missing", GUIDE, "물품%20반환증.md", "없는문서.md", "broken link"),
    ("anchor", GUIDE, "## 반환증", "## 인도 서류", "missing_section"),
    ("redirect", GUIDE, "물품%20반환증.md#반환증", "재발급%20접수처.md#재발급", "fact_or_destination_changed"),
    ("body", "CK-MARK", "물품%20반환증.md#반환증", "재발급%20접수처.md#재발급", "wrong_citation"),
    ("edge", "CK-MARK", "basis: [CK-TICKET]", "basis: [CK-REISSUE]", "dependency_lost"),
    ("value", DESK, "value: 안내 창구", "value: 분실물 센터", "fact_or_destination_changed"),
    ("source", DESK, "[SRC-DESK]", "[SRC-TICKET]", "fact_or_destination_changed"),
]


def proposals():
    for line in (HERE.parent/"transfer"/"responses.jsonl").read_text("utf-8").splitlines():
        row = json.loads(line)
        if row["changes"]:
            yield row


def offline(root, *args):
    # Execute trusted code from this checkout. Never execute the proposed scripts.
    proc = subprocess.run([sys.executable, "-B", str(ROOT/"preservation.py"), "--root", str(root), *args],
                          encoding="utf-8", capture_output=True)
    check(proc.returncode in (0,1,2) and proc.stdout,proc.stderr)
    return proc.returncode, json.loads(proc.stdout)


def model_call(root, task, argv, payload):
    script = ROOT/"knowledge-management"/"L4"/TASKS[task]/"scripts/run.py"
    # Use the unmodified fixture's runner and catalog before installing any proposal.
    program = root/script.relative_to(ROOT)
    out = subprocess.check_output([sys.executable,"-B",str(program),"--target-domain",DOMAIN,*argv,"-"],
                                  input=json.dumps(payload,ensure_ascii=False),encoding="utf-8")
    return json.loads(out)


def apply_fixture(root, edits):
    allowed = {PATHS[k] for k in (GUIDE,DESK,"CK-DESK","CK-MARK","CK-FOUND")}
    for edit in edits:
        check(edit["path"] in allowed,"unexpected test path")
        file = root/edit["path"]
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(edit["markdown"],encoding="utf-8")


def mutate(edits, fault):
    name,key,old,new,_ = fault
    changed=deepcopy(edits)
    item=next(c for c in changed if c["path"]==PATHS[key])
    if name=="stale":
        item["expected_version"]="0.9.0"
    else:
        check(old in item["markdown"], "missing mutation "+name)
        item["markdown"]=item["markdown"].replace(old,new)
    return changed


def compatibility():
    """Exercise prior tool inputs on current code. No historical answer is rescored."""
    records = list(map(json.loads,(HERE.parent/"transfer"/"responses.jsonl").read_text("utf-8").splitlines()))
    check(len(records)==len(PLAN) and {r["id"] for r in records}==PLAN.keys(),"missing records")
    total=0
    for row in records:
        case,mode=PLAN[row["id"]]
        with workspace(case=="DB") as root:
            kb=agent(root,case)
            initial=prepare(kb,case,mode)
            check(initial["system"] and bool(initial["tools"])==(mode=="direct"),"entry point")
            for req in row["requests"]:
                response=invoke(kb,mode,req)
                check("response" in response and not response["response"].get("written"),"unexpected tool result")
                total+=1
    return dict(inputs=len(records),calls=total)


def run():
    passes=[]
    rejections=[]
    with workspace() as root:
        # Freeze the old domain before loading even the first proposed file.
        code, baseline = offline(root,"capture",DOMAIN)
        check(code==0,"baseline capture")
        snapshot = root/"before.json"
        snapshot.write_text(json.dumps(baseline,ensure_ascii=False),encoding="utf-8")
        seed = root/DOMAIN
        original = {p:p.read_bytes() for p in seed.rglob("*.md")}

        def reset():
            for p in seed.rglob("*.md"):
                if p not in original:
                    p.unlink()
            for p,content in original.items():
                p.write_bytes(content)

        def disk(edits, check_agent=False):
            # Intentionally leave catalog.json unchanged to prove that check reads the files.
            apply_fixture(root,edits)
            try:
                code, report = offline(root,"check",str(snapshot))
                if check_agent:
                    rebuild(root)
                    script = root/"knowledge-management"/"L4"/TASKS["review"]/"scripts/run.py"
                    for command in (["start"],["prefetch",json.dumps(dict(id=GUIDE))]):
                        raw = subprocess.check_output(
                            [sys.executable,"-B",str(script),"--target-domain",DOMAIN,
                             "--baseline",str(snapshot),*command],encoding="utf-8")
                        packet=json.loads(raw)
                        check(packet["preservation_check"]==report,"wrong review packet")
                        if command[0]=="prefetch":
                            check(not packet["tools"],"unexpected worker tools")
                            check(packet["preservation_plan"]["fingerprint"]!=report["baseline"],
                                  "current plan confused with old baseline")
                return code, report
            finally:
                reset()
                if check_agent:
                    rebuild(root)

        active=None
        for row in proposals():
            task="revise" if row["case"]=="EA" else "register"
            if row["mode"]=="direct":
                plan=model_call(root,task,["call","preservation_plan"],dict(ids=[GUIDE]))
            else:
                plan=model_call(root,task,["prefetch"],dict(id=GUIDE))["preservation_plan"]
            check(plan["fingerprint"]==baseline["fingerprint"],"inconsistent baseline")
            edits=row["changes"]
            preview=model_call(root,task,["call","preview_change"],
                               dict(reason="기존 제안 재검사",changes=edits,baseline_id=plan["fingerprint"]))
            check(not preview["written"] and all(p.read_bytes()==v for p,v in original.items()),"preview wrote files")
            exit_code, after=disk(edits, check_agent=row['case']=='EA')
            check(exit_code==0 and after["status"]=="preserved" and preview["preservation"]==after,
                  "valid edit failed "+row["id"])
            passes.append(dict(id=row["id"],mode=row["mode"],files=len(edits),status=after["status"],
                               moves=after["transfers"],unready=after["unready_tasks"]))
            if task=="revise" and row["mode"]=="direct":
                active=edits
        check(len(passes)==4 and active,"missing model edits")
        kb=Knowledge("revise",target_domain=DOMAIN,root=root)
        for fault in FAULTS:
            name,*_,reason=fault
            bad=mutate(active,fault)
            try:
                result=kb.call("preview_change",dict(reason="단일 오류 주입",changes=bad))
            except ValueError as exc:
                check(name in {"stale","missing"} and reason in str(exc), "unrelated rejection "+str(exc))
                if name=="missing":
                    code,report=disk(bad)
                    check(code==2 and reason in report["error"],"missing file on disk")
                rejections.append(dict(id=name,preview=reason,disk="not_applicable" if name=="stale" else "invalid"))
                continue
            report=result["preservation"]
            check(result["status"]=="blocked" and reason in {i["code"] for i in report["issues"]},name)
            code,after=disk(bad, check_agent=name=='body')
            check(code==1 and after==report,"independent check "+name)
            rejections.append(dict(id=name,preview=reason,disk=after["status"]))
        # Removing unstructured exceptions must not look like a lossless transfer.
        guide = root/PATHS[GUIDE]
        text = guide.read_text(encoding="utf-8")
        guide.write_text(text.replace("## 반환증\n", "## 반환증\n\n별도 신청 건은 담당자 확인이 필요하다.\n"),
                         encoding="utf-8")
        _,qualified = offline(root,"capture",DOMAIN)
        snapshot.write_text(json.dumps(qualified,ensure_ascii=False),encoding="utf-8")
        code,manual=disk(active)
        check(code==1 and manual["status"]=="needs_review" and
              any(i["code"]=="qualifier_check" for i in manual["review"]),"silent qualifier loss")
        check(verify(root,baseline)["status"]=="preserved","unclean fixture")
    return dict(version=kb.version, baseline=baseline["fingerprint"], valid=passes, faults=rejections,
                missing_exception=manual["review"],compatibility=compatibility())


if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))

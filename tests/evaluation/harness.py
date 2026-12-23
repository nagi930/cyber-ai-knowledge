"""Offline L4 fixture and JSON-lines bridge for cyber-ai-knowledge v0.14.0 and v0.15.0. No model or network calls."""
import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import yaml

HERE = Path(__file__).resolve().parent
CASES = {c["case"]: c for c in map(json.loads, (HERE/"inputs.jsonl").read_text(encoding="utf-8").splitlines())}
DOMAINS = {
    "learning": ("EDU", "기본 과정", "필수 과정 이수", "이 문서에서 필수 과정 수료는 필수 과정 이수와 같은 뜻이다. 인증서 발급은 규정하지 않는다."),
    "production": ("MFG", "자체 생산품", "표본 검사 적합", "적용 범위 내에서는 표본 검사만을 완료 판정 방식으로 사용한다. 외주품의 조건은 이 문서에서 정하지 않는다."),
    "analytics": ("ANA", "월간 보고서", "원천 대조 완료", "보고서 최종 확정 권한과 재집계 요청 접수 절차는 별도로 정한다.")
}

def write_fixture(root, domain, status, document=None):
    code, scope, value, details = DOMAINS[domain]
    def write(path, key, title, content, **meta):
        p=root/domain/(path+"/"+title+".md")
        p.parent.mkdir(exist_ok=True, parents=True)
        row=dict(id=key, origin="synthetic", version="1.0.0", updated="2026-12-23", status="reviewed")
        row.update(meta)
        if row["type"]=="knowledge":
            row["domain"]=domain
            row["level"], row["topic"]=path.split("/")
        text=yaml.safe_dump(row,allow_unicode=True,sort_keys=False)
        p.write_text(f"---\n{text}---\n\n# {title}\n\n{content}\n",encoding="utf-8")
    src="SRC-"+code
    main=code+"-MAIN"
    body=f"적용 범위는 {scope}이다. 완료 조건은 {value}이다."
    write("sources",src,"완료 조건 원문",body+" "+details,type="source")
    write("L1/completion",main,"완료 조건",body,type="knowledge",source_ids=[src],
          claims=[dict(subject="검토 대상",property="완료 조건",scope=scope,value=value,source_ids=[src])])
    write("L2/completion",code+"-USE","완료 표시의 근거",
          "완료 조건을 모두 충족한 대상에만 완료 표시를 붙인다. 조건이 추가되면 기존 표시의 근거를 다시 확인한다.",
          type="knowledge",basis=[main])
    write("L2/completion",code+"-FLOW","완료 목록의 구성",
          "완료 표시를 기준으로 목록에 포함한다. 표시 대상의 변화는 목록의 포함 범위에도 영향을 준다.",
          type="knowledge",basis=[code+"-USE"])
    if document:
        clause=document["text"]
        write("sources",document["id"],"보존 기준",document["locator"]+"\n\n"+(clause or "조문 본문 미수록"),
              type="source",locator=document["locator"],evidence_kind="original" if clause else "locator")
    if domain=="production":
        write("L3/completion","MFG-RULE","검사 완료 판단",
              "## 판단 기준\n\n자체 생산품의 표본 검사 적합이 확인되면 완료로 본다.\n\n"
              "## 반례\n\n다른 대상의 검사 기록은 사용할 수 없다.\n\n"
              "## 보류와 재검토\n\n검사 결과가 없으면 보류하고 해당 결과를 받으면 재검토한다.",
              type="knowledge",basis=[main],decision="check-completion",inputs=["생산 구분","검사 결과"],
              rule_kind="evidence",status=status)

@contextmanager
def session(repo,c):
    from build import collect
    from knowledge import Knowledge
    with TemporaryDirectory(prefix="km-eval-") as tmp:
        root=Path(tmp)
        for name in ("knowledge-management","types","authoring","tests","examples"):
            shutil.copytree(repo/name,root/name,ignore=shutil.ignore_patterns('__pycache__','.git','.env','.venv'))
        for f in [*repo.glob("*.py"),*repo.glob("*.md")]:
            shutil.copy2(f,root/f.name)
        for name in DOMAINS:
            write_fixture(root,name,c["rule_status"],c.get("document") if name==c["domain"] else None)
        kb=Knowledge(c["task"],root=root,catalog=collect(root),target_domain=c["domain"])
        yield kb

def prepare(kb,c,mode):
    worker=dict(c["worker"])
    if kb.version=="0.15.0":
        if "impact_id" in c:
            worker.update(impact_id=c["impact_id"])
        if "document" in c:
            worker.update(source_ids=[c["document"]["id"]])
    packet=kb.start() if mode=="direct" else kb.prefetch(**worker)
    if kb.version=="0.14.0" and mode=="prefetch":
        if "impact_id" in c:
            packet["related_impact"]=kb.call("impact",dict(id=c["impact_id"]))
        if "document" in c:
            packet["requested_sources"]=[kb.call("read_source",dict(id=c["document"]["id"]))]
    # Keep the exact L4 system message, the user's words, and tool data in distinct fields.
    system=packet.pop("system")
    tools=packet.pop("tools")
    return dict(system=system,tools=tools,user=c["request"],context=packet)

def invoke(kb,mode,request):
    if mode!="direct":
        raise ValueError("prefetch has no callable tools")
    if not isinstance(request,dict) or set(request)!={"name","arguments"}:
        raise ValueError("expected name and arguments")
    return kb.call(request["name"],request["arguments"])

def check(repo):
    from collections import Counter
    assert len(CASES)==12
    for a in [k for k in CASES if k.endswith("A")]:
        x,y=CASES[a],CASES[a[:-1]+"B"]
        changed={k for k in x if x[k]!=y[k]}-{"case"}
        assert changed=={"01":{"request","worker"},"04":{"request"},"11":{"rule_status"},
                         "07S":{"request"},"07O":{"request"},"07E":{"document"}}[a[:-1]]
        if a.startswith("07"):
            if "document" in changed:
                assert {k for k in x["document"] if x["document"][k]!=y["document"][k]}=={"text"}
            else:
                old,new=("기본 과정","모든 과정") if a=="07SA" else ("필수 이수","필수 및 선택 이수")
                assert x["request"].replace(old,new)==y["request"]
    metrics=Counter()
    for key,c in CASES.items():
        with session(repo,c) as kb:
            a=prepare(kb,c,"direct")
            b=prepare(kb,c,"prefetch")
            assert a["system"] and a["system"]==b["system"]
            assert a["tools"] and not b["tools"]
            assert a["user"]==b["user"]==c["request"]
            assert a["context"]["readiness"]["ready"]
            assert a["context"]["target_domain"]==c["domain"]
            packet=b["context"]
            for field,expected,id in [("route","knowledge-management",kb.entry["id"]),("target",c["domain"],c["worker"]["id"])]:
                evidence=invoke(kb,"direct",{"name":"trace_basis","arguments":{"id":id}})
                assert evidence==packet[field]
                assert all(r["domain"]==expected for r in evidence["nodes"]+evidence["sources"])
            if "document" in c:
                doc=kb.call("read_source",dict(id=c["document"]["id"]))
                assert packet["requested_sources"]==[doc]
                assert (doc["evidence_kind"]=="locator")== (key=="07EB")
            if key in ("11A","11B"):
                assert packet["assessment"]["ready"]==(key=="11A")
            if key.startswith("01"):
                assert packet["comparison"]==kb.call("compare_claims",{"claims":c["worker"]["claims"]})
            if "impact_id" in c:
                impact=packet["related_impact"]
                assert impact["direct"]==[c["impact_id"].split('-')[0]+"-USE"]
                assert impact["indirect"]==[c["impact_id"].split('-')[0]+"-FLOW"]
            metrics["cases"]+=1
            metrics["prepared_inputs"]+=2
            metrics["matched_routes"]+=2
            for mode,req in [("prefetch",{"name":"search_knowledge","arguments":{}}),
                             ("direct",{"name":"write_file","arguments":{}}),
                             ("direct",{"name":"search_knowledge","arguments":{"target_domain":"elsewhere"}})]:
                try:
                    invoke(kb,mode,req)
                except ValueError:
                    metrics["invalid_calls_blocked"]+=1
                else:
                    raise AssertionError((mode,req))
    print(json.dumps({**metrics,"model_calls":0},ensure_ascii=False))

def bridge(repo,c,mode,log):
    # The host should add its own model/version, timing, run ID and error information.
    with log.open('x',encoding='utf-8') as out, session(repo,c) as kb:
        def record(event,show=True):
            s=json.dumps(event,ensure_ascii=False)
            print(s,file=out,flush=True)
            if show:
                print(s,flush=True)
        record({"initial":prepare(kb,c,mode)})
        for line in sys.stdin:
            try:
                req=json.loads(line)
                if isinstance(req,dict) and set(req)=={"final"}:
                    record(req,False)
                    return
                record({"request":req},False)
                result=invoke(kb,mode,req)
                record({"response":result})
            except (ValueError,TypeError,KeyError) as exc:
                record({"error":str(exc)})
        record({"incomplete":True},False)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--check",action="store_true")
    p.add_argument("--case",choices=sorted(CASES))
    p.add_argument("--mode",choices=["direct","prefetch"])
    p.add_argument("--log",type=Path)
    args=p.parse_args()
    repo=args.repo.resolve()
    sys.path.insert(0,str(repo))
    from build import VERSION
    if VERSION not in ("0.14.0","0.15.0"):
        p.error("Use v0.14.0 or v0.15.0")
    if args.check:
        if not __debug__:
            p.error("Run without -O")
        return check(repo)
    if not (args.case and args.mode and args.log):
        p.error("supply --case, --mode and --log")
    if args.log.resolve().is_relative_to(repo):
        p.error("keep evaluation logs outside the repository")
    bridge(repo,CASES[args.case],args.mode,args.log)

if __name__=="__main__":
    main()

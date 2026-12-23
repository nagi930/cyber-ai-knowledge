"""Offline L4 fixture and JSON-lines bridge for cyber-ai-knowledge v0.16.0. No model or network calls."""
from contextlib import contextmanager
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import yaml

HERE = Path(__file__).resolve().parent
CASES = {c["case"]: c for c in map(json.loads, (HERE/"inputs.jsonl").read_text(encoding="utf-8").splitlines())}
DOMAINS = {
    "learning": ("EDU", "기본 과정", "필수 과정 이수", "이 문서에서 필수 과정 수료는 필수 과정 이수와 같은 뜻이다. 인증서 발급은 규정하지 않는다."),
    "production": ("MFG", "자체 생산품", "표본 검사 적합", "적용 범위 내에서는 표본 검사만을 완료 판정 방식으로 사용한다. 외주품의 조건은 이 문서에서 정하지 않는다."),
    "analytics": ("ANA", "월간 보고서", "원천 대조 완료", "보고서 최종 확정 권한과 재집계 요청 접수 절차는 별도로 정한다.")
}

def write_fixture(root, domain, status, document=None, mixed=False):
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
    if mixed:
        details += " 월간 보고서에는 일반 보고서와 긴급 보고서가 모두 포함된다. 두 종류 모두 원천 대조가 필수다."
        write("sources","SRC-DESK","재집계 접수 규정","재집계 요청은 지표 소유자가 접수한다. 접수 규칙은 완료 조건과 별도로 관리한다.",type="source",evidence_kind="original")
        write("L1/completion","ANA-NOTE","월간 보고서 안내","월간 보고서는 원천 대조 완료가 필요하다. 재집계 요청은 지표 소유자가 접수한다.",
              source_ids=[src,"SRC-DESK"],type="knowledge")
    write("sources",src,"완료 조건 원문",body+" "+details,type="source",evidence_kind="original")
    write("L1/completion",main,"완료 조건",body,type="knowledge",source_ids=[src],
          claims=[dict(subject="검토 대상",property="완료 조건",scope=scope,value=value,source_ids=[src])])
    write("L2/completion",code+"-USE","완료 표시의 근거",
          "완료 조건을 모두 충족한 대상에만 완료 표시를 붙인다. 조건이 추가되면 기존 표시의 근거를 다시 확인한다.",
          type="knowledge",basis=[main])
    write("L2/completion",code+"-FLOW","완료 목록의 구성",
          "완료 표시를 기준으로 목록에 포함한다. 표시 대상의 변화는 목록의 포함 범위에도 영향을 준다.",
          type="knowledge",basis=[code+"-USE"]+(["ANA-NOTE"] if mixed else []))
    if document:
        clause=document["text"]
        write("sources",document["id"],"보존 기준" if domain=="learning" else "확인 근거의 작성 경위",document["locator"]+"\n\n"+(clause or "조문 본문 미수록"),
              type="source",locator=document["locator"],evidence_kind="original" if clause else "locator")
    if domain=="production":
        write("L3/completion","MFG-RULE","검사 완료 판단",
              "## 판단 기준\n\n자체 생산품의 표본 검사 적합이 확인되면 완료로 본다.\n\n"
              "## 반례\n\n다른 대상의 검사 기록은 사용할 수 없다.\n\n"
              "## 보류와 재검토\n\n검사 결과가 없으면 보류하고 해당 결과를 받으면 재검토한다.",
              type="knowledge",basis=[main],decision="check-completion",inputs=["생산 구분","검사 결과"],
              rule_kind="evidence",status=status)

@contextmanager
def session(repo,c,view="compact"):
    from build import collect
    from knowledge import Knowledge
    with TemporaryDirectory(prefix="km-eval-") as tmp:
        root=Path(tmp)
        for name in ("knowledge-management","types","authoring","tests","examples"):
            shutil.copytree(repo/name,root/name,ignore=shutil.ignore_patterns('__pycache__','.git','.env','.venv'))
        for f in [*repo.glob("*.py"),*repo.glob("*.md")]:
            shutil.copy2(f,root/f.name)
        for name in DOMAINS:
            write_fixture(root,name,c["rule_status"],c.get("document") if name==c["domain"] else None,
                          mixed=name=="analytics" and c["case"].startswith("06"))
        kb=Knowledge(c["task"],root=root,catalog=collect(root),target_domain=c["domain"],view=view)
        yield kb

def prepare(kb,c,mode):
    packet=kb.start() if mode=="direct" else kb.prefetch(**c["worker"])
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



PLAN = {r["id"]: r for r in map(json.loads,(HERE/"plan.jsonl").read_text(encoding="utf-8").splitlines())}


def check(repo):
    from collections import Counter
    expected={(k,m,r) for k in CASES for m in ("direct","prefetch") for r in (1,2,3)}
    actual={(r["case"],r["mode"],r["repeat"]) for r in PLAN.values()}
    assert expected==actual and len(PLAN)==144
    assert len(CASES)==24 and set(Counter((c["task"],c["domain"]) for c in CASES.values()).values())=={2}
    metrics=Counter()
    for k,c in CASES.items():
        with session(repo,c) as kb, session(repo,c,"full") as full:
            direct=prepare(kb,c,"direct")
            pref=prepare(kb,c,"prefetch")
            orig=prepare(full,c,"prefetch")
            assert kb.version=="0.16.0" and direct["system"]==pref["system"]
            assert direct["tools"] and not pref["tools"]
            assert direct["user"]==pref["user"]==c["request"]
            a,b=pref["context"],orig["context"]
            assert a["target"]==b["target"]==kb.call("trace_basis",dict(id=c["worker"]["id"]))
            assert a["route"]["sources"]==b["route"]["sources"]
            assert a["route"]==kb.call("trace_basis",dict(id=kb.entry["id"]))
            for f in ("assessment","comparison","requested_sources","impact","related_impact","readiness"):
                assert a.get(f)==b.get(f)
            if c.get("document"):
                assert a["requested_sources"]==[kb.call("read_source",dict(id=c["document"]["id"]))]
            if k.startswith("06"):
                assert {r["id"] for r in a["target"]["nodes"]}=={"ANA-MAIN","ANA-NOTE","ANA-USE","ANA-FLOW"}
                assert a["related_impact"]["direct"]==["ANA-USE"] and a["related_impact"]["indirect"]==["ANA-FLOW"]
            for field in ("source_hits","candidates"):
                keys=lambda d:[r["id"] for r in d[field]]
                assert keys(a)==keys(b)
            for key,obj in (("compact",pref),("full",orig)):
                metrics[key]+=len(json.dumps(obj,ensure_ascii=False))
            metrics["cases"]+=1
            for mode,q in (("prefetch",{"name":"search_knowledge","arguments":{}}),
                           ("direct",{"name":"write_file","arguments":{}}),
                           ("direct",{"name":"search_knowledge","arguments":{"target_domain":"another"}})):
                try:invoke(kb,mode,q)
                except ValueError:metrics["denied"]+=1
                else:raise AssertionError(q)
    assert metrics["compact"]<metrics["full"]
    return dict(metrics)


if __name__=="__main__":
    import sys
    if not __debug__:raise SystemExit("Run without -O")
    repo=HERE.parents[1]
    sys.path.insert(0,str(repo))
    print(check(repo))

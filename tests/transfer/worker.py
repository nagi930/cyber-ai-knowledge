"""Regression probe for requesting an explicit target without impact permission."""
import json

from trial import ROUTES, rows, workspace, preview, agent, put, output
from fixture import DOMAIN, Knowledge
from taxonomy import check


def probe():
    result=[]
    changes=next(r["changes"] for r in rows("responses.jsonl") if r["case"]=="EA" and r["mode"]=="direct")
    with workspace() as root:
        preview(agent(root,"EA"),"EA",changes)
        for state in ("before","draft","reviewed"):
            if state!="before":
                put(root,changes,state=="reviewed")
            for task,entry,*_ in ROUTES:
                kb=Knowledge(task,DOMAIN,root)
                check(set(kb.tools)=={"assess_task","trace_basis"}, "unexpected task permissions")
                for attempt in (lambda: kb.call("impact",dict(id=entry)),
                                lambda: kb.prefetch(impact_id=entry)):
                    try:
                        value=attempt()
                    except ValueError as e:
                        check(str(e)=="unavailable tool impact", "unrelated rejection")
                    else:
                        check(state=="draft" and value["retrieval"]=="needs_review","impact available")
                try:
                    data=kb.prefetch(id=entry)
                except ValueError as e:
                    check(str(e)=="unavailable tool impact" and state!="draft","unexpected prefetch error")
                    outcome=str(e)
                else:
                    check("impact" not in data and not data["tools"],"expanded permissions")
                    check(data==output(root,task,"prefetch",json.dumps(dict(id=entry))),"runner mismatch")
                    if state=="draft":
                        check("target" not in data and data["retrieval"]=="needs_review","used draft")
                    else:
                        check(data["target"]==kb.call("trace_basis",{"id":entry}),"incomplete target")
                    outcome=data["retrieval"]
                result.append(dict(version=kb.version,step=state,task=entry,result=outcome))
    return result


if __name__=="__main__":
    print(json.dumps(probe(),ensure_ascii=False,indent=2))

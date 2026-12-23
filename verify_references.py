"""Check explicit reference expectations against Markdown, without updating the catalog."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote

from build import collect
from knowledge import Knowledge, ROOT
from taxonomy import check, edges, strings


def linked_files(root, row, section=None):
    """Inline links in one document or H2, using the same link syntax as build.py."""
    text = re.sub(r"^```.*?^```[ \t]*$", "", row["content"], flags=re.M | re.S)
    if section:
        parts = re.findall(r"^## "+re.escape(section)+r"[ \t]*$([\s\S]*?)(?=^## |\Z)", text, re.M)
        check(len(parts)==1, "missing or ambiguous heading "+section)
        text = parts[0]
    base = (root/row["path"]).parent
    targets = []
    for url in re.findall(r"\]\(([^)\n]+)\)",text):
        path = unquote(url.split("#")[0])
        if path and not path.startswith(("https://","http://","mailto:")):
            targets.append((base/path).resolve().relative_to(root).as_posix())
    return targets


def verify(root, spec):
    root = Path(root).resolve()
    check(set(spec) <= {"domain","links","routes","claims"} and
          any(spec.get(k) for k in ("links","routes","claims")), "empty or invalid reference specification")
    data = collect(root)
    kb = Knowledge(domain=spec["domain"], root=root, catalog=data)
    result = {"links":0,"routes":0,"claims":0}
    for link in spec.get("links",[]):
        check(set(link) in ({"from","to"},{"from","to","section"}) and strings(link["to"],True),
              "invalid link specification")
        key = link["from"]
        heading = link.get("section")
        if "section" in link:
            check(isinstance(heading,str) and heading.strip(),"empty heading")
        actual = linked_files(root,kb.read(key),heading)
        expected = [(kb.source(k) if k in kb.sources else kb.read(k))["path"] for k in link["to"]]
        check(sorted(set(actual))==sorted(expected), "misdirected link "+key+" "+(heading or ""))
        result["links"] += 1
    for route in spec.get("routes", []):
        check(set(route)=={"chain","sources"} and strings(route["chain"],True) and
              strings(route["sources"],True),"invalid route specification")
        chain = route["chain"]
        start = chain[0]
        check(kb.read(start).get("level")=="L4","route must start at L4 "+start)
        check(kb.assess_task(basis=[start])["ready"],"task not ready "+start)
        trace = kb.trace(start)
        for a,b in zip(chain,chain[1:]):
            check(b in edges(kb.read(a),kb.criteria), "wrong basis "+a+" -> "+b)
        actual = sorted(r["id"] for r in trace["sources"])
        check(actual==sorted(route["sources"]), "wrong source "+start)
        result["routes"] += 1
    for criterion in spec.get("claims", []):
        check(set(criterion)=={"id","claim"} and isinstance(criterion["claim"],dict),"invalid claim test")
        key = criterion["id"]
        check(criterion["claim"] in kb.read(key).get("claims",[]),"lost claim "+key)
        result["claims"] += 1
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec",type=Path)
    args=parser.parse_args()
    try:
        print(json.dumps(verify(ROOT,json.loads(args.spec.read_text(encoding="utf-8")))))
    except (KeyError,TypeError,ValueError,OSError) as error:
        parser.error(str(error))

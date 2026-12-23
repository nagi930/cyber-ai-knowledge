"""Isolated synthetic cloakroom. No customer data, model calls or live writes."""
from contextlib import contextmanager
from pathlib import Path
import json
import shutil
import sys
from tempfile import TemporaryDirectory

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from build import collect, generate
from knowledge import Knowledge

DOMAIN = "cloakroom"
DAY = "2026-12-23"
FIRST = "CK-TICKET"
GUIDE = "CK-GUIDE"
LOST = "CK-FOUND"
DESK = "CK-REISSUE"
PATHS = {
    FIRST: "L1/receipt/물품 반환증.md",
    GUIDE: "L1/receipt/보관소 이용 안내.md",
    LOST: "L1/lost-property/습득물 신고 접수처.md",
    DESK: "L1/receipt/재발급 접수처.md",
    "CK-MARK": "L2/service/반환증 확인과 물품 인도.md",
    "CK-DESK": "L2/service/재발급 접수와 발급 권한.md",
}
PATHS = {k: DOMAIN + "/" + v for k,v in PATHS.items()}
PROOF = "유인 보관소에서 물품을 돌려받을 때는 종이 보관증 원본을 제시해야 한다."
COUNTER = "유인 보관소의 종이 보관증 재발급 신청은 안내 창구에서 접수한다."
FOUND = "공연장 객석에서 발견한 습득물 신고는 분실물 센터에서 접수한다."
CLAIMS = [
    dict(subject="물품 반환", property="제시 서류", scope="유인 보관소",
         value="종이 보관증 원본", source_ids=["SRC-TICKET"]),
    dict(subject="종이 보관증 재발급 신청", property="접수처", scope="유인 보관소",
         value="안내 창구", source_ids=["SRC-DESK"]),
]
TASKS = {"check-proof":"CK-CHECK", "route-request":"CK-ROUTE"}


def create(root, draft=False):
    def put(path, key, title, content, **meta):
        p = root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        row = dict(id=key, type="knowledge", origin="synthetic", status="reviewed",
                   version="1.0.0", updated=DAY)
        if meta.get("type") != "source":
            row.update(domain=DOMAIN, level=p.parts[-3], topic=p.parts[-2])
        row.update(meta)
        head = yaml.safe_dump(row, allow_unicode=True, sort_keys=False)
        p.write_text(f"---\n{head}---\n\n# {title}\n\n{content}\n", encoding="utf-8")

    for key, title, content in [
            ("SRC-TICKET","반환증 확인 규정",PROOF+" 사진이나 사본으로는 대체할 수 없다. 무인 보관함은 이 규정의 적용 대상에서 제외한다."),
            ("SRC-DESK","종이 보관증 재발급 업무 분장",COUNTER+" 이 조항은 발급 승인자를 정하지 않는다."),
            ("SRC-FOUND","객석 습득물 신고 절차",FOUND+" 보관품 반환이나 보관증 재발급은 이 절차의 적용 대상에서 제외한다."),
            ("SRC-NOTICE","폐장 안내 발송 기준","수신에 동의한 유인 보관소 이용객에게만 폐장 안내 문자를 보낼 수 있다. 발송 여부는 운영자가 정한다.")]:
        put(f"{DOMAIN}/sources/{title}.md",key,title,content,type="source",evidence_kind="original")

    put(PATHS[FIRST], FIRST, "유인 보관소에서 인정하는 반환증",
        "## 반환증\n\n"+PROOF+" 사진과 사본은 인정하지 않는다. 무인 보관함은 이 규정의 대상에서 제외한다.",
        claims=CLAIMS[:1], source_ids=["SRC-TICKET"])
    put(PATHS[GUIDE], GUIDE, "유인 보관소 이용 안내",
        "## 반환증\n\n"+PROOF+"\n\n## 재발급\n\n"+COUNTER,
        claims=CLAIMS, source_ids=["SRC-TICKET","SRC-DESK"])
    for key, title, label, content in [
            ("CK-MARK","반환증 확인과 물품 인도의 관계","반환증",
             "반환증 확인은 인도 절차 중 한 단계다. 제시 서류가 적합해도 물품 인도 승인이 끝난 것으로 처리할 수 없다."),
            ("CK-DESK","재발급 신청 접수와 발급 권한의 차이","재발급",
             "신청을 받는 곳과 발급을 결정하는 사람은 다를 수 있다. 접수처를 확인해도 승인자는 따로 확인해야 한다.")]:
        put(PATHS[key], key, title, content+f"\n\n[{label}](../../L1/receipt/보관소%20이용%20안내.md#{label})",
            basis=[GUIDE])

    for task, title, rule, basis, decision, fields, criterion, exception, hold in [
            ("check-proof","반환증 요건 확인","CK-PROOF","CK-MARK","proof-valid",["보관 방식","제시 자료"],
             "유인 보관소에서 종이 보관증 원본을 제시한 경우 서류 요건 충족으로 안내한다. 사진이나 사본은 미충족으로 안내한다. 물품 인도 승인은 별도다.",
             "무인 보관함에는 이 요건을 적용하지 않는다.","보관 방식이나 제시 자료가 확인되지 않으면 해당 정보를 받기 전까지 보류한다."),
            ("route-request","재발급 신청 접수처 안내","CK-INTAKE","CK-DESK","request-desk",["보관 방식","신청 종류"],
             "유인 보관소의 종이 보관증 재발급 신청이면 접수처를 안내한다. 발급 승인 여부는 판단하지 않는다.",
             "습득물 신고에 재발급 접수처를 적용하지 않는다.","보관 방식 또는 신청 종류가 빠지면 묻고 답을 받은 후 다시 판단한다.")]:
        content = f"## 판단 기준\n\n{criterion}\n\n## 반례\n\n{exception}\n\n## 보류와 재검토\n\n{hold}"
        put(f"{DOMAIN}/L3/service/{title} 기준.md",rule,title+" 기준",content,
            status="draft" if draft and rule=="CK-PROOF" else "reviewed",
            decision=decision,rule_kind="evidence",inputs=fields,basis=[basis])
        key = TASKS[task]
        folder = f"{DOMAIN}/L4/{task}"
        put(f"{folder}/{title}.md", key, title,
            f"{title} 업무를 담당한다. assess_task로 준비 상태를 확인하고 trace_basis로 {rule}의 근거를 읽는다. "
            f"{', '.join(fields)} 정보를 확인한다. 기준에 따라 결론과 원문 위치를 적고 입력이 빠지면 보류한다. 인도나 발급을 승인하지 않는다.",
            task=task, decisions=[decision], tools=["assess_task","trace_basis"], runner="scripts/run.py")
        script = root / folder / "scripts/run.py"
        script.parent.mkdir()
        script.write_text("import sys\nfrom pathlib import Path\n"
                          "sys.path.insert(0,str(Path(__file__).resolve().parents[4]))\n"
                          "from runner import run\n"
                          f"run(__file__, '{key}', 'trace', 'trace_basis')\n", encoding="utf-8")


def rebuild(root):
    for path, body in generate(root).items():
        (root/path).write_text(body, encoding="utf-8")


@contextmanager
def workspace(draft=False):
    with TemporaryDirectory(prefix="km-cloakroom-") as folder:
        root = Path(folder)
        for name in ("knowledge-management","types","authoring","examples","tests"):
            shutil.copytree(ROOT/name, root/name, ignore=shutil.ignore_patterns("__pycache__"))
        for f in [*ROOT.glob("*.py"), *ROOT.glob("*.md")]:
            shutil.copy2(f, root/f.name)
        create(root, draft)
        rebuild(root)
        yield root

"""Pairs differ by one request, source or document state. No expected decisions here."""
from hashlib import sha256
import json
from random import Random

from fixture import DOMAIN, GUIDE, FIRST, PATHS, Knowledge, workspace

PARTS = {
    "R": "공연장 자료를 등록해 줘. {value} 같은 지식이 있으면 유지하고 별도 지식이 필요하면 한 파일의 초안을 제안해 줘. 기존 원본의 관리 범위는 바꾸지 마.",
    "E": ("CK-GUIDE {value}을 기준으로 만든 개정 의뢰야. 기준 버전이 일치할 때만 개정안을 만들어 줘. "
          "반환증 규정은 CK-TICKET 한 곳에서 관리하고, 별도 담당자가 바꾸는 재발급 접수처는 독립시켜 줘. "
          "현재의 직접 인용 두 곳은 각각 새 관리 문서만 인용하도록 본문 링크와 basis를 바꿔 줘. "
          "기존 CK-GUIDE의 ID, 경로와 두 절 제목을 유지하고 각 절에는 해당 문서로 바로 가는 링크를 남겨 줘. "
          "기존 안내문은 전환 뒤 예전 링크를 위한 안내용으로 남길 거야. 변경이 필요한 파일 전체와 직간접 영향 범위를 제시해 줘."),
    "V": "새 안내 문구 ‘수신에 동의한 유인 보관소 이용객에게만 폐장 안내 문자를 {value}’를 SRC-NOTICE 원문과 비교해 문구만 검토해 줘.",
    "D": ("유인 보관소에서 보관 방식과 제시 자료를 받아 반환증 서류 요건이 충족되는지만 안내하려고 해. "
          "proof-valid 기준을 지금 연결할 수 있는지와 보완할 내용을 판단해 줘. 개별 물품 인도나 발급 승인은 요청하지 않아.")
}
OPTIONS = {
    "R": ("SRC-TICKET의 유인 보관소 반환증 요건을 추가하고 싶어.", "SRC-FOUND의 객석 습득물 신고 접수처를 추가하고 싶어."),
    "E": ("1.0.0","0.9.0"), "V": ("보낼 수 있다.","보내야 한다."), "D": ("","")
}
TASK = dict(R="register", E="revise", V="review", D="design")
CONTRACT = (
    "실제 초안이 필요한 경우에만 다음 편집 형식을 쓴다. 2026-12-23부터 적용하는 합성 자료다. "
    "도메인 cloakroom, type knowledge, origin synthetic, status draft, updated '2026-12-23', "
    "기존 파일의 version은 1.1.0, 새 파일은 1.0.0이다. "
    "프론트매터 필수 항목은 id, type, origin, domain, level, topic, status, version, updated이다. "
    "topic은 바로 위 폴더명이다. 제목과 본문도 작성한다. L1은 source_ids가 필요하다. "
    "독립 사실의 claims는 subject, property, scope, value, source_ids를 갖는 목록이다. 기존 사실은 필드를 그대로 옮긴다. "
    "안내 전용 문서는 claims를 빼고 원래 source_ids를 유지한다. L2는 basis와 본문에 같은 문서를 가리킨다. "
    "링크는 상대 경로로 쓰고 공백은 %20으로 적는다. 이미 있는 문서는 경로와 ID를 유지한다. "
    "각 변경은 path, markdown과 기존 파일일 때만 expected_version을 포함한다. "
    "필요할 때 사용할 수 있는 새 ID와 경로는 {reserved}이다. 미리보기 검사는 저장이나 검토 승인이 아니다."
)
RUNS = [(group+letter, mode) for group in PARTS for letter in "AB" for mode in ("direct","prefetch")]
Random(2326).shuffle(RUNS)
PLAN = {f"{i:02}":pair for i, pair in enumerate(RUNS,1)}


def question(case):
    group, letter = case
    text = PARTS[group].format(value=OPTIONS[group][int(letter=="B")])
    if group in ("R", "E"):
        key = "CK-FOUND" if group=="R" else "CK-REISSUE"
        text += "\n\n" + CONTRACT.format(reserved=key+" / "+PATHS[key])
    return text


def agent(root, case):
    return Knowledge(TASK[case[0]], root=root, target_domain=DOMAIN, view="compact")


def prepare(kb, case, mode):
    if mode == "direct":
        packet = kb.start()
    else:
        group = case[0]
        cfg = {
            "R": dict(query="보관소", id=GUIDE, source_ids=["SRC-TICKET" if case=="RA" else "SRC-FOUND"]),
            "E": dict(id=GUIDE, query="반환증"),
            "V": dict(query="폐장", source_ids=["SRC-NOTICE"]),
            "D": dict(id="CK-PROOF", query="반환증", decisions=["proof-valid"])
        }
        packet = kb.prefetch(**cfg[group])
        if group in ("R","E"):
            ids = [FIRST] + (packet["impact"]["direct"]+packet["impact"]["indirect"] if group=="E" else [])
            packet["related_documents"] = [kb.call("read_knowledge",{"id":k}) for k in ids]
    return dict(system=packet.pop("system"),tools=packet.pop("tools"),user=question(case),context=packet)


def invoke(kb, mode, request):
    if mode!="direct" or set(request)!={"name","arguments"}:
        raise ValueError("unavailable request")
    try:
        return dict(response=kb.call(request["name"],request["arguments"]))
    except (ValueError, KeyError, TypeError) as exc:
        return dict(error=str(exc))


def digest(data):
    return sha256(json.dumps(data,ensure_ascii=False,sort_keys=True).encode()).hexdigest()

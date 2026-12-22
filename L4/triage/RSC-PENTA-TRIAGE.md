---
id: RSC-PENTA-TRIAGE
level: L4
type: 제품 관제 절차
topic: RSC
origin: proposed
waf_vendor: Penta Security
task: triage
basis:
- RSC-PENTA-CHECK
- RSC-PENTA-LOG
- RSC-PENTA-POLICY
source_ids: []
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WAPPLES 탐지 근거와 요청 본문을 연결하는 관제 절차

**발췌에 보이는 단어를 탐지 위치로 보고하기 전에 같은 요청의 탐지 상세를 찾는다.** 예를 들어 `match_location`이 비어 있다면 “요약에 문서 이름만 보입니다. 어느 입력을 탐지했는지는 확인되지 않았습니다”라고 시작한다.

## 1. 경보와 탐지 상세 연결

`read_event`에서 서비스와 시각, 시간대, 메서드, 경로, 요청 식별값과 최종 조치를 읽는다. 사전 조회 결과를 먼저 본다. 직접 조회하면 `explore_catalog`에 Penta Security와 공개 CVE를 넣고 `RSC-10`에서 `trace_basis`로 좁힌다. `read_knowledge`에서 `RSC-PENTA-LOG`를, `read_source`에서 `PENTA-LOG`를 읽는다. 공개 검색에는 원문과 식별값을 보내지 않는다.

Control Center 상세가 제공된 경우 기간과 URI로 찾은 결과 중 같은 요청만 남긴다. 탐지 구간과 사유가 어느 입력을 가리키는지 함께 적는다. 상세가 없으면 수집 이력과 발췌 범위를 본다(`read_collection_history`, `read_request_evidence`). 표시용 본문에서 제거한 값을 추정하지 않는다.

## 2. 탐지, 조치, 처리 분리

- 해당 룰이 차단할 수 있었는지 당시 정책에서 확인한다. `lookup_rule_registry`로 룰과 정책 버전을 대조할 수 있어도 대응 수위나 요청별 조치는 알 수 없다. 그 둘이 빠졌다면 실제 차단 원인은 보류한다. (`RSC-PENTA-POLICY`)
- `read_asset_context`에서 서비스가 각 입력을 쓰는 목적과 영향 조건을 확인한다. `read_correlated_events`에서 같은 요청의 같은 입력이 일반 검색과 달리 어떤 동작을 일으켰는지 확인한다. 다른 요청의 기록을 제외하고 남은 자료가 오류뿐이면 판정을 보류한다. (`RSC-PENTA-CHECK`)

## 3. 다음 근무자에게 전달할 내용

다음은 상세가 없고 격리 관측만 있는 합성 보고다.

> WAPPLES가 도움말 요청을 차단했습니다. 표시 구간과 사유가 없어 문서 이름과 검색어 중 어느 쪽을 탐지했는지 모릅니다. 같은 요청의 격리 기록에서 검색어를 만드는 중 별도 작업 요청이 거부돼 공격 시도로 판단합니다. 운영 서버 실행 여부는 확인하지 못했습니다.

제공되지 않은 도구는 실행했다고 쓰지 않는다. 담당자에게 해당 요청의 표시 구간과 탐지 사유, 당시 대응 설정과 조치 기록을 함께 요청하도록 인계한다. 새 자료가 오면 그 자료가 뒷받침하는 문장만 수정한다.

## 근거와 출처

- [RSC-PENTA-CHECK / WAPPLES 경보에서 같은 요청과 같은 입력을 판별하는 기준](../../L3/RSC-PENTA-CHECK.md)
- [RSC-PENTA-LOG / WAPPLES 탐지 상세에서 구분할 입력 위치와 탐지 사유](../../L1/facts/RSC-PENTA-LOG.md)
- [RSC-PENTA-POLICY / WAPPLES에서 탐지한 룰과 차단을 결정한 정책](../../L1/facts/RSC-PENTA-POLICY.md)

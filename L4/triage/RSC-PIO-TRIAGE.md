---
id: RSC-PIO-TRIAGE
level: L4
type: 제품 관제 절차
topic: RSC
origin: proposed
waf_vendor: PIOLINK
task: triage
basis:
- RSC-PIO-CHECK
- RSC-PIO-LOG
- RSC-PIO-APPLY
source_ids: []
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WEBFRONT-K 경보의 처리 장비 확인과 교대 보고

가장 먼저 **이 요청을 받은 장비에서 그 시각에 전용 시그니처를 쓰고 있었는지** 확인한다. 발표만 있다면 “파이오링크가 전용 시그니처를 배포했습니다. 이 요청을 차단한 규칙은 확인되지 않았습니다”라고 기록하고 요청 자체를 조사한다.

## 1. 처리 장비와 당시 정책 찾기

`read_event`에서 서비스, 시각과 시간대, 요청 식별값, 메서드와 경로를 묶는다. `action`은 최종 조치로 적고 분석자가 붙인 `reported_cve`와 구분한다. 사전 조회 결과가 있으면 재사용한다. 직접 찾을 때는 `explore_catalog`에 PIOLINK와 공개 CVE를 넣고 `RSC-10`에서 `trace_basis`로 이 경로를 찾는다. `read_knowledge`에서 공지 범위를, `read_source`에서 `PIO-RSC` 요약을 확인한다. 사건 식별값은 공개 지식 검색에 넣지 않는다.

접근 기록과 보안 상세가 제공됐다면 같은 요청을 받은 장비를 찾는다. 감사 기록과 변경 결과에서 해당 서비스에 처음 반영된 시각을 확인한다. 다른 장비나 파일 수신 기록만 있으면 시점을 확정하지 않는다. `lookup_rule_registry`가 제공하는 규칙과 정책 버전의 연결만으로는 실제 적용 시각이나 차단 사유를 확인할 수 없다. (`RSC-PIO-APPLY`)

## 2. 요청의 목적을 별도로 확인하기

제공된 사건 도구만 사용한다. `read_request_evidence`로 발췌에서 가린 위치와 보관본의 범위를 확인한다. 필요하면 `read_collection_history`에서 어떤 정보가 사라졌는지 본다. `read_asset_context`의 당시 기능 명세와 RSC 지원 여부를 확인한다. `read_correlated_events`에서 같은 요청, 같은 입력을 처리할 때 정상 동작과 달라진 점을 찾는다.

식별값이 충돌하면 그 기록을 제외한다. 형식 오류만 있으면 공격 판정을 보류한다. 같은 입력에서 정상 검색에 없는 작업이 요청됐다면 관찰된 단계와 환경을 적는다. 운영 서버의 수신 여부와 실행 결과는 운영 기록이 있을 때만 바꾼다. (`RSC-PIO-CHECK`)

## 3. 한 번에 인계할 자료

다음은 격리 관측이 있고 정책 이력이 없는 합성 예시다.

> 15시 21분 도움말 요청이 차단됐습니다. 격리 분석에서 검색어를 만드는 중 별도 작업 요청이 거부돼 공격 시도로 판단합니다. 전용 시그니처가 차단했는지와 운영 서버에서 실행됐는지는 모릅니다. 장비 담당자는 이 요청의 보안 상세와 처리 장비의 당시 서비스 정책 적용 이력을 대조해 주세요.

근거 필드와 요청 식별값을 내부 인계에 남긴다. 추가 기록이 없으면 같은 조회를 반복하지 않는다.

## 근거와 출처

- [RSC-PIO-CHECK / WEBFRONT-K 차단 시각과 전용 시그니처 적용 이력의 대조 기준](../../L3/RSC-PIO-CHECK.md)
- [RSC-PIO-LOG / WEBFRONT-K 보안 로그, 접근 로그와 감사 로그의 역할](../../L1/facts/RSC-PIO-LOG.md)
- [RSC-PIO-APPLY / WEBFRONT-K 이중화 구성에서 적용 시각을 확인할 장비](../../L1/facts/RSC-PIO-APPLY.md)

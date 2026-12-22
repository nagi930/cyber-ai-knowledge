---
id: RSC-MON-TRIAGE
level: L4
type: 제품 관제 절차
topic: RSC
origin: proposed
waf_vendor: MONITORAPP
task: triage
basis:
- RSC-MON-CHECK
- RSC-MON-SCOPE
- RSC-MON-LOG
source_ids: []
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# 모니터랩 패턴의 출처와 적용 판본 확인 절차

**보고서에서 옮긴 번호와 제품이 경보에 남긴 번호를 분리한다.** 현장 규칙이 확인되지 않으면 공개 자료의 설명까지만 기록하고 실제 탐지와 차단은 각각 근거를 찾는다. (`RSC-MON-CHECK`)

## 1. 패턴의 출처 식별

`read_event` 또는 제공된 경보에서 서비스, 요청 식별 정보와 시간대, 제품, 규칙 단서와 조치를 읽는다. 번호를 누가 적었는지 불분명하면 장비가 남긴 값이라고 가정하지 않는다. 보고서에서 읽은 패턴 번호를 장비 규칙 ID로 `lookup_rule`에 넣지 않는다.

worker가 제공한 MONITORAPP 경로가 맞으면 재사용한다. 직접 찾을 때는 공개된 취약점 단서와 제품으로 `explore_catalog`를 조회한 뒤 `RSC-10`에서 `trace_basis`로 좁힌다. `read_knowledge`에서 번호별 문서를, `read_source`에서 `MON-EN`의 대응 목록 요약을 확인한다. 범용과 전용의 구분을 유지한다.

## 2. 현장 판본과 정책 확인

1. 설치 형태, 소프트웨어 판본, 당시 패턴 갱신본과 적용 정책을 확인한다. `RSC-MON-SCOPE`에 따라 번호와 이름, 연결된 취약점을 대조한다.
2. `RSC-MON-LOG`에서 판본에 맞는 설명을 선택한다. AIWAAP-VE v6.0.0 AWS의 패턴별 CVE 조회는 용도를 확인할 경로다. AIWAF-VE v5.0.2의 `Action`은 요청 조치를 읽을 위치다. 판본이 확인되지 않으면 특정 메뉴를 사용했다고 쓰지 않는다.
3. `lookup_rule_registry`가 제공되면 대장과 정책 버전의 관계를 확인한다. 패턴 사용 상태와 개별 요청에서의 일치는 당시 정책과 탐지 상세에서 확인한다. 요청 전체의 차단만 확인되면 패턴별 원인은 보류한다.

## 3. 요청 분석과 재개 조건

`RSC-10`의 공통 절차로 의심 위치와 실제 입력의 용도, 서버의 처리 환경을 대조한다. 변환이 쟁점이면 수집 담당자에게 보관본과 변환 이력을 요청하도록 인계한다. 보고서 표기만으로 가려진 값을 재구성하지 않는다.

패턴 대응이 불명확하면 장비 담당자에게 판본별 패턴 대장을, 실제 조치가 불명확하면 같은 요청의 패턴별 처리 내역을 지정한다. 확보한 공개 근거와 현장 확인 범위, 독립된 요청 판정과 운영 영향을 나눠 기록하고 추가 자료가 없는 경로의 조회를 종료한다.

## 근거와 출처

- [RSC-MON-CHECK / 모니터랩 패턴 번호의 출처와 차단 사유 판정 기준](../../L3/RSC-MON-CHECK.md)
- [RSC-MON-SCOPE / 모니터랩의 공개 패턴 번호와 제품별 적용 범위](../../L1/facts/RSC-MON-SCOPE.md)
- [RSC-MON-LOG / AIWAF-VE의 요청별 조치와 AIWAAP-VE의 패턴별 CVE 조회 범위](../../L1/facts/RSC-MON-LOG.md)

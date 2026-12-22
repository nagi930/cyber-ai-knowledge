---
id: RSC-PENTA-EVALUATE
level: L4
type: 제품 평가 기준
topic: RSC
origin: proposed
waf_vendor: Penta Security
task: evaluate
basis:
- RSC-PENTA-CHECK
- RSC-PENTA-LOG
- RSC-PENTA-POLICY
source_ids: []
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WAPPLES 분석에서 발췌를 탐지 근거로 오인한 문장 교정

“`Guide`가 보여서 WAPPLES가 검색어 공격을 막았다”는 문장에는 **보인 글자, 탐지한 입력과 차단한 이유**가 한데 섞여 있다. 먼저 `Guide`가 어디에 적혀 있었는지 확인한다.

`RSC-11`의 Penta Security 경로에서 `trace_basis`와 `read_source` 또는 사전 조회 자료로 Control Center가 제공하는 정보를 확인한다. 실제로 평가할 때는 보고서에 인용한 사건 자료까지 대조한다. 기능이 있다는 이유로 이번 상세를 봤다고 인정하지 않는다.

| 보고서에서 발견한 문제 | 확인할 자료 | 대체 문장 |
| --- | --- | --- |
| 같은 URI의 다른 행을 인용했다. | 두 자료의 요청 식별값 | 다른 요청의 상세를 제외하니 이 건의 탐지 위치는 남지 않는다. |
| 요약 첫 단어를 표시 구간으로 썼다. | 수집 범위와 원래 탐지 상세 | 요약에 문서 이름이 남았다. 탐지 구간은 전달되지 않았다. |
| 표시가 검색어에 있어 코드가 실행됐다고 썼다. | 탐지 근거와 운영 서버의 처리 기록 | 방화벽이 검색어를 지목했다. 운영 서버에서의 실행은 확인되지 않았다. |
| 탐지만 하도록 설정한 룰을 차단 원인으로 썼다. | 당시 정책과 요청별 조치 | 해당 룰은 탐지했다. 실제 차단을 지시한 룰은 따로 찾아야 한다. |

원문과 수정문을 함께 남기고 근거 필드와 누락된 자료를 지정한다. 독립된 격리 관측이 같은 요청의 검색어에서 별도 작업을 확인했다면 시도 판단은 유지한다. 그 관측 자체가 다른 요청이면 시도 판단도 다시 검토한다. (`RSC-PENTA-CHECK`)

## 근거와 출처

- [RSC-PENTA-CHECK / WAPPLES 경보에서 같은 요청과 같은 입력을 판별하는 기준](../../L3/RSC-PENTA-CHECK.md)
- [RSC-PENTA-LOG / WAPPLES 탐지 상세에서 구분할 입력 위치와 탐지 사유](../../L1/facts/RSC-PENTA-LOG.md)
- [RSC-PENTA-POLICY / WAPPLES에서 탐지한 룰과 차단을 결정한 정책](../../L1/facts/RSC-PENTA-POLICY.md)

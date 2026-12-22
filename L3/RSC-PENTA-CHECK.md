---
id: RSC-PENTA-CHECK
level: L3
type: 제품 판단 기준
topic: RSC
origin: proposed
waf_vendor: Penta Security
basis:
- RSC-PENTA-FLOW
- RSC-PENTA-LOG
- RSC-PENTA-POLICY
- RSC-COMPARE
- RSC-9
source_ids: []
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WAPPLES 경보에서 같은 요청과 같은 입력을 판별하는 기준

**같은 주소가 찍힌 두 행을 바로 합치면 다른 사람의 요청으로 차단 사유를 설명할 수 있다.** 먼저 한 요청을 가리키는지 확인하고, 그다음에 탐지 위치와 처리된 입력이 같은지 확인한다. 어느 단계까지 맞았는지에 따라 보고 문장이 바뀐다. (`RSC-PENTA-FLOW`)

## 15시 21분에 들어온 두 번의 도움말 검색

합성 사건 `req-c31`을 조사한다. 같은 시각 `req-c32`도 `POST /help`로 들어왔다. 두 요청은 모두 `label=Guide`로 시작한다. 다음 표의 상세는 대조 방법을 보여 주기 위해 가정한 자료다. (`RSC-PENTA-LOG`)

| 추가로 본 자료 | 채택할 판단 | 남은 한계 |
| --- | --- | --- |
| 경로와 발췌만 같다. | 두 건 모두 후보로 둔다. | 어느 행인지 정하지 못했다. |
| 상세는 c32를, 경보는 c31을 가리킨다. | 이 상세를 c31 조사에서 뺀다. | c31의 원래 차단 기록은 남긴다. |
| c31의 상세가 문서 이름인 `label`을 표시했다. | 방화벽이 문서 이름을 지목했다. | 검색어가 탐지됐다고 쓸 수 없다. |
| c31의 상세가 `argument`를 표시했고 사유도 그 값을 지목했다. | 같은 검색어를 조사할 근거가 생겼다. | 서버가 그 값을 어떻게 처리했는지는 아직 모른다. |
| 이 룰은 당시 탐지만 하도록 설정돼 있었다. | 이 룰을 차단 원인에서 제외한다. | 다른 룰의 조치 내역을 찾아야 한다. |

현재 설정과 과거 감사 기록이 다르면 사건 당시 실제로 적용한 버전을 확인한다. 요청별 차단 근거가 해당 룰을 명시할 때 비로소 차단 사유에 포함한다. (`RSC-PENTA-POLICY`)

## 독립된 처리 기록으로 판단 유지하기

같은 요청의 격리 기록에서 `body.argument`가 정상 대조와 달리 별도 작업을 요구했다면 공격 시도를 뒷받침한다. 방화벽의 표시가 문서 이름에 있었어도 이 판단은 유지한다. “두 자료 모두 검색어를 탐지했다”는 문장만 거둔다.

일반 검색어와 같은 문자열 처리만 확인했다면 그 입력에 대한 정상 설명은 강해진다. 다른 의심 구간이 남았다면 따로 검토한다. 형식 오류 하나로는 정상도 공격도 결정하지 않는다. (`RSC-COMPARE`, `RSC-9`)

## 근거와 출처

- [RSC-PENTA-FLOW / WAPPLES가 표시한 구간과 도움말 서버가 읽은 값의 관계](../L2/RSC-PENTA-FLOW.md)
- [RSC-PENTA-LOG / WAPPLES 탐지 상세에서 구분할 입력 위치와 탐지 사유](../L1/facts/RSC-PENTA-LOG.md)
- [RSC-PENTA-POLICY / WAPPLES에서 탐지한 룰과 차단을 결정한 정책](../L1/facts/RSC-PENTA-POLICY.md)
- [RSC-COMPARE / React2Shell 경보에서 인용문, 제출 제한 위반과 복원 단계의 이상을 가르는 법](RSC-COMPARE.md)
- [RSC-9 / React2Shell / 반례](RSC-9.md)

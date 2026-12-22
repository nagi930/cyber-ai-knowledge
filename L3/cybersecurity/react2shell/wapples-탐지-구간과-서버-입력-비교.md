---
id: RSC-PENTA-CHECK
level: L3
type: knowledge
domain: cybersecurity
tags: [제품 판단 기준]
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
version: 0.11.0
updated: '2026-12-22'
---

# WAPPLES의 React2Shell 탐지 구간과 서버가 처리한 입력을 대조하는 기준

**요청이 같은지, 같은 입력을 가리키는지, 그 룰로 차단했는지**를 차례로 구분한다. 한 단계가 확인돼도 다음 단계가 성립하지 않을 수 있다. 특히 탐지 구간과 별도 분석 기록의 위치가 다르면 무엇을 확인한 자료인지 각각 남긴다. (`RSC-PENTA-FLOW`)

## 탐지 상세의 채택 조건

| 확인한 자료 | 채택할 판단 | 제한 또는 재검토 조건 |
| --- | --- | --- |
| 기간과 URI만 일치 | 관련 요청 후보로 남긴다. | 여러 건 중 어느 요청인지 식별할 추가 기록이 필요하다. |
| 요청의 연결 정보가 다름 | 연결이 풀릴 때까지 다른 요청의 상세는 제외한다. | 전달 중 식별값이 바뀐 기록이 확인되면 다시 대조한다. 원래 경보의 조치는 유지한다. |
| 같은 요청이지만 표시 구간이 없음 | 전달된 발췌의 범위만 확인한다. | 처음 보이는 단어를 일치값으로 확정하지 않는다. |
| 같은 요청에서 다른 입력을 지목 | WAF가 표시한 필드와 서버가 처리한 필드를 각각 적는다. | 두 자료가 같은 동작을 독립적으로 입증한다고 합치지 않는다. |
| 동일 입력의 구간과 탐지 사유를 함께 확인 | 해당 룰이 그 입력을 지목했다는 근거로 쓴다. | 입력의 기능과 서버 처리 단계는 별도 명세와 관측이 필요하다. |

필드 안에서의 위치는 원문과 표시본의 변환 관계를 확인한 뒤 비교한다. 여러 룰의 근거가 섞인 경우에는 룰별로 어떤 구간을 가리키는지 구분한다. (`RSC-PENTA-LOG`)

## 차단 사유와 공격 판단의 분기

당시 정책에서 해당 룰이 탐지만 하도록 설정됐다면 그 룰을 차단 사유에서 제외한다. 차단할 수 있었더라도 실제로 차단을 지시한 근거가 없으면 관여 여부는 보류한다. 현재 설정과 과거 적용 이력이 다르면 요청 시점에 유효한 설정을 확인한다. (`RSC-PENTA-POLICY`)

원래 표시 구간이 없어도 별도 보관 자료가 같은 요청과 같은 입력을 가리키면 그 동작은 독립적으로 검토할 수 있다. 처리 기록의 요청 연결까지 틀리면 그 관측에 의존한 주장도 거둔다. 정상 작업으로 설명할 수 있는 오류만 남으면 단정하지 않는다. (`RSC-COMPARE`, `RSC-9`)

## 근거와 출처

- [RSC-PENTA-FLOW / WAPPLES 탐지 구간과 서버가 처리한 입력의 연결 원리](../../../L2/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력의-연결.md)
- [RSC-PENTA-LOG / WAPPLES Control Center의 탐지 구간과 탐지 근거](../../../L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md)
- [RSC-PENTA-POLICY / WAPPLES 룰 적용 여부와 대응 수위의 의미](../../../L1/cybersecurity/react2shell/facts/wapples-규칙-적용과-대응-수위.md)
- [RSC-COMPARE / React2Shell 의심 입력의 용도와 처리 단계별 증거 대조](의심-입력의-용도와-처리-증거-대조.md)
- [RSC-9 / 같은 React2Shell 의심 입력에 대한 판정이 달라지는 조건](요청-판정을-바꾸는-반례.md)

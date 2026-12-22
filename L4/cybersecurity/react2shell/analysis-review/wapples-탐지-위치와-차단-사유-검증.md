---
id: RSC-PENTA-EVALUATE
level: L4
type: knowledge
domain: cybersecurity
entry_id: RSC-11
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
version: 0.11.0
updated: '2026-12-22'
---

# WAPPLES의 React2Shell 분석에서 탐지 위치와 차단 사유 검증

보고서가 인용한 문구의 출처를 먼저 찾는다. **전달된 발췌, 장비가 표시한 부분, 서버가 해석한 값**은 서로 다른 자료다. `RSC-11`의 Penta Security 경로나 사전 조회 결과에서 `RSC-PENTA-CHECK`를 읽고 원래 입력과 제출 답변을 대조한다.

## 인용 근거의 검증

| 점검할 연결 | 검토 방법 | 문제가 있을 때 수정할 부분 |
| --- | --- | --- |
| 경보와 탐지 행 | 서비스와 시각, 같은 요청을 구분할 기록을 대조한다. | URI만 같거나 요청이 다르면 해당 상세에 의존한 주장을 분리한다. |
| 인용문과 탐지 부분 | 표시한 구간이 원문의 어느 필드에 속하고 그 룰의 탐지 사유와 맞는지 본다. | 발췌만 있다면 위치 단정을 철회한다. 다른 필드의 동작을 옮겨 쓰지 않는다. |
| 탐지와 차단 | 당시 룰 적용 여부, 대응 수위, 같은 요청의 실제 조치가 이어지는지 확인한다. | 탐지에만 관여한 룰을 차단 이유로 쓴 부분만 고친다. |
| 탐지와 운영 결과 | 실제 처리 환경과 서버의 독립 관측을 찾는다. | 강조 표시를 실행 증거로 사용한 문장을 고친다. |

`RSC-PENTA-LOG`는 제품의 표시 기능을 설명한다. 검토자가 그 기능을 확인했다는 사실로 제출자가 원본을 읽었다고 인정하지 않는다. `RSC-PENTA-POLICY`에 따라 현재 설정과 사건 당시의 적용 상태를 구분한다.

## 교정 결과

제출 답변의 문장마다 사용한 기록의 위치와 적용 범위를 남긴다. 잘못 연결한 자료를 제외해도 독립된 입력 관측이 있으면 그 판단은 다시 평가한다. 실제로 확보한 근거만 사용해 수정문을 작성하고 부족한 자료와 다음 검토 조건을 지정한다.

## 공통 업무로 돌아가기

[공통 평가 절차 / RSC-11](공통-주장별-근거-검증.md)

## 근거와 출처

- [RSC-PENTA-CHECK / WAPPLES의 React2Shell 탐지 구간과 서버가 처리한 입력을 대조하는 기준](../../../../L3/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력-비교.md)
- [RSC-PENTA-LOG / WAPPLES Control Center의 탐지 구간과 탐지 근거](../../../../L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md)
- [RSC-PENTA-POLICY / WAPPLES 룰 적용 여부와 대응 수위의 의미](../../../../L1/cybersecurity/react2shell/facts/wapples-규칙-적용과-대응-수위.md)

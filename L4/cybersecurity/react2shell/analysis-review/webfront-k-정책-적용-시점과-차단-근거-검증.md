---
id: RSC-PIO-EVALUATE
level: L4
type: knowledge
domain: cybersecurity
entry_id: RSC-11
topic: RSC
origin: proposed
waf_vendor: PIOLINK
task: evaluate
basis:
- RSC-PIO-CHECK
- RSC-PIO-APPLY
source_ids: []
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WEBFRONT-K의 React2Shell 분석에서 정책 적용 시점과 차단 근거 검증

전용 시그니처가 차단했다는 주장에는 **해당 장비에 제때 적용됐다는 근거와 그 요청에서 동작했다는 근거**가 모두 필요하다. `RSC-11`의 PIOLINK 경로에서 `RSC-PIO-CHECK`를 읽고 보고서가 이 두 단계를 하나로 처리했는지 확인한다. 사전 조회 결과가 있으면 같은 제품과 시점에 관한 자료인지 대조한다.

## 시간 순서의 검증

1. 인용한 시각이 공급자 발표일인지 파일 수신, 설정 변경, 실제 적용 중 어느 작업을 가리키는지 원래 기록에서 찾는다.
2. 요청과 변경 내역이 같은 장비와 서비스에 속하는지, 시간대와 시계 차이를 고려해도 선후 관계가 분명한지 확인한다. 다른 장비의 기록이면 이력에 의존한 부분만 제외한다. (`RSC-PIO-APPLY`)
3. 사건 이후 갱신을 근거로 이전 판본까지 배제했다면 최초 활성화라고 볼 직접 근거를 찾는다. 이전 판본을 유지했을 가능성이 남으면 신규 판본과 구분해 평가한다.

## 결론의 강도와 수정 범위

공급자의 배포 사실, 현장의 사용 가능성, 요청별 일치, 실제 차단 사유를 차례로 대조한다. 제출 답변이 마지막으로 입증한 단계보다 앞서 나갔다면 해당 문장과 빠진 기록을 지정한다. 실제 차단 사유를 확인하지 못했더라도 별도 원문과 처리 흔적에 근거한 공격 판단을 함께 취소하지 않는다.

평가에는 검토한 주장, 증거 위치와 시각의 의미, 유지할 부분, 수정문과 재검토 조건을 담는다. 검증 자료 자체가 없을 때와 근거 없이 사실을 단정했을 때를 구별한다.

## 공통 업무로 돌아가기

[공통 평가 절차 / RSC-11](공통-주장별-근거-검증.md)

## 근거와 출처

- [RSC-PIO-CHECK / WEBFRONT-K에서 React2Shell 전용 시그니처를 차단 사유로 판단하는 기준](../../../../L3/cybersecurity/react2shell/webfront-k-전용-시그니처-차단-사유-판정.md)
- [RSC-PIO-APPLY / WEBFRONT-K 이중화 환경의 정책 적용 대상과 시점](../../../../L1/cybersecurity/react2shell/facts/webfront-k-이중화-장비의-정책-적용-시점.md)

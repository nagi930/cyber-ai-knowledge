---
id: RSC-PIO-SELECT
level: L4
type: knowledge
domain: cybersecurity
entry_id: RSC-12
topic: RSC
origin: proposed
waf_vendor: PIOLINK
task: select
basis:
- RSC-PIO-CHECK
- RSC-PIO-APPLY
source_ids: []
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WEBFRONT-K의 React2Shell 정책 적용 이력을 비교하는 학습 사례 선정

장비와 변경 이력을 연결하는 능력을 평가하려면 **관측한 시각이 어떤 작업의 시각인지** 학습 입력에서 알 수 있어야 한다. `RSC-12`의 PIOLINK 사전 조회 또는 직접 탐색으로 `RSC-PIO-CHECK`와 `RSC-PIO-APPLY`의 조건을 확인한다.

## 서로 구별해야 하는 과제

| 과제 | 공통으로 제공할 자료 | 한 가지씩 달리할 조건 |
| --- | --- | --- |
| 처리 장비 식별 | 같은 서비스의 요청 기록, 변경 작업과 완료 시점 | 변경 대상에 요청 처리 장비가 포함되는지 |
| 활성화 시점 해석 | 같은 처리 장비와 정책, 시각 비교가 가능한 변경 이력 | 요청 뒤 작업이 최초 활성화인지 기존 규칙의 갱신인지 |
| 실제 차단 사유 확인 | 요청 당시 사용할 수 있었던 시그니처와 최종 조치 | 같은 요청에서 시그니처와 차단을 연결하는 증거가 있는지 |

시계 오차로 순서를 정할 수 없거나 작업 대상이 모호하면 차단 원인을 확정하는 과제에서 제외한다. 빠진 증거가 무엇인지 식별하는 과제는 별도로 검토할 수 있다. 정책 적용 자료만으로 요청의 공격 여부나 서버 실행을 분류하는 문제를 만들지 않는다.

## 선정 결과와 분리 기준

학습자에게 제공하는 기록과 정답 해설을 분리하고 결과를 가르는 조건을 기록한다. 장비 이름이나 시각만 바꾼 같은 사건은 한 그룹으로 관리한다. 평가에 쓴 그룹은 제외한다. 배정 이력이 확인되지 않으면 검토 대기에 둔다.

## 공통 업무로 돌아가기

[공통 사례 선정 절차 / RSC-12](공통-학습-과제-선정과-사례-분리.md)

## 근거와 출처

- [RSC-PIO-CHECK / WEBFRONT-K에서 React2Shell 전용 시그니처를 차단 사유로 판단하는 기준](../../../../L3/cybersecurity/react2shell/webfront-k-전용-시그니처-차단-사유-판정.md)
- [RSC-PIO-APPLY / WEBFRONT-K 이중화 환경의 정책 적용 대상과 시점](../../../../L1/cybersecurity/react2shell/facts/webfront-k-이중화-장비의-정책-적용-시점.md)

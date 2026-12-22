---
id: RSC-PENTA-SELECT
level: L4
type: knowledge
domain: cybersecurity
entry_id: RSC-12
topic: RSC
origin: proposed
waf_vendor: Penta Security
task: select
basis:
- RSC-PENTA-CHECK
- RSC-PENTA-LOG
source_ids: []
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WAPPLES의 React2Shell 탐지 구간과 원래 요청을 연결하는 학습 사례 선정

요청을 고르는 과제와 입력의 의미를 해석하는 과제를 구분한다. 같은 입력에서 두 조건이 동시에 달라지면 어느 차이로 판단했는지 검증하기 어렵다. `RSC-12`의 Penta Security 경로 또는 사전 조회 결과로 `RSC-PENTA-CHECK`와 `RSC-PENTA-LOG`의 조건을 확인한다.

## 과제별 비교 조건

| 과제 | 고정할 자료 | 하나만 바꿀 조건 | 평가할 능력 |
| --- | --- | --- | --- |
| 탐지 상세 채택 | URI, 관측 시각, 표시 구간과 탐지 사유 | 상세가 같은 요청과 연결되는지 | 동일 주소의 다른 요청을 제외하고 원래 조치 기록은 유지하는지 |
| 입력 위치 해석 | 동일 요청, 필드별 기능 명세, 독립 처리 관측 | 탐지 구간이 가리키는 필드 | 같은 요청 안에서 다른 입력을 관측한 자료를 분리하는지 |
| 전달 손실 판단 | 동일 탐지와 원문 | 표시 구간이 외부 요약에 보존되는지 | 전달된 발췌와 장비가 실제로 지목한 위치를 구분하는지 |

## 제외와 재검토 조건

원래 구간을 확인할 수 없는 자료로 정확한 일치 위치를 맞히게 하지 않는다. 정상적인 업무 사용을 입증하려면 실제 의심 위치의 기능 명세가 필요하다. 차단 사유를 묻는 과제에는 룰별 대응과 조치가 있어야 한다. 부족한 경우 추가 자료를 고르는 과제로 한정한다.

동일한 원본에서 만든 화면 요약과 상세, 다른 필드 표시는 한 그룹으로 묶는다. 선정 사유와 답안은 학습 입력과 분리한다. 평가에 쓴 그룹은 제외하고 배정 이력이 없으면 보류한다.

## 공통 업무로 돌아가기

[공통 사례 선정 절차 / RSC-12](공통-학습-과제-선정과-사례-분리.md)

## 근거와 출처

- [RSC-PENTA-CHECK / WAPPLES의 React2Shell 탐지 구간과 서버가 처리한 입력을 대조하는 기준](../../../../L3/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력-비교.md)
- [RSC-PENTA-LOG / WAPPLES Control Center의 탐지 구간과 탐지 근거](../../../../L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md)

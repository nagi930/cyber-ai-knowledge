---
id: RSC-PIO-TRIAGE
level: L4
type: knowledge
domain: cybersecurity
entry_id: RSC-10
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
version: 0.11.0
updated: '2026-12-22'
---

# WEBFRONT-K의 React2Shell 경보에서 처리 장비와 정책 적용 시점을 확인하는 절차

**요청을 받은 장비와 변경 작업의 대상이 같은지 먼저 확인한다.** 장비를 연결하지 못하면 특정 시그니처의 적용 여부를 유보하고 별도로 확보한 입력 증거는 계속 검토한다. (`RSC-PIO-CHECK`)

## 1. 배포 공지와 현장 정보 분리

`read_event` 또는 제공된 경보에서 서비스, 요청 식별 정보, 시각과 시간대, 경로와 조치를 읽는다. 분석자가 붙인 CVE와 원래 장비에서 기록한 규칙 정보를 구분한다.

worker가 준비한 PIOLINK 경로가 맞으면 재사용한다. 직접 찾을 때는 `explore_catalog`에 제품과 공개 취약점 단서를 넣고 `RSC-10`에서 `trace_basis`로 제품 경로를 읽는다. `read_source`에서 `PIO-RSC`의 배포 범위를 확인한다. 게시물 번호를 규칙 번호로 조회하지 않는다.

## 2. 증거 상태에 따른 조회와 중단

| 확인할 대상 | 자료가 있을 때 | 자료가 부족할 때 |
| --- | --- | --- |
| 처리 장비 | 전달 내역과 접근 기록에서 같은 요청을 찾고 장비와 서비스 정책을 연결한다. | 장비 담당자에게 처리 장비를 구분할 기록을 요청한다. 다른 장비의 반영 이력으로 대체하지 않는다. |
| 시그니처 적용 | 변경 대상과 실제 반영 결과를 대조한다. 최초 활성화인지 갱신인지 확인하고 필요하면 직전 판본까지 살핀다. | 파일 수신이나 설정 저장만 확인되면 정책 담당자에게 해당 서비스의 반영 결과를 요청한다. |
| 차단 사유 | 보안 상세에서 일치한 기준과 차단을 지시한 근거를 분리한다. | 집계나 최종 조치만 있으면 개별 원인은 보류한다. 해당 요청의 상세가 확보될 때 재개한다. |

`RSC-PIO-APPLY`와 `RSC-PIO-LOG`를 적용한다. 이 자료들이 모두 사건 도구로 제공된다고 가정하지 않는다. `lookup_rule_registry`는 규칙과 정책 버전을 대조하는 데 쓰며 실제 반영 시각이나 차단 원인을 반환하지 않는다.

## 3. 요청 판단과 인계

`RSC-10`의 절차에 따라 원문 범위, 당시 기능 명세와 연결된 처리 관측을 확인한다. 전용 시그니처를 원인에서 제외해도 다른 공격 근거는 유지한다. 공개 배포, 적용 가능성, 차단 사유와 운영 영향을 각각 확인한 자료에 연결해 기록한다. 확보할 수 없는 자료는 담당자와 재검토 조건을 지정한 뒤 해당 조회를 종료한다.

## 공통 업무로 돌아가기

[공통 경보 분석 절차 / RSC-10](공통-요청과-서버-영향-근거-확인.md)

## 근거와 출처

- [RSC-PIO-CHECK / WEBFRONT-K에서 React2Shell 전용 시그니처를 차단 사유로 판단하는 기준](../../../../L3/cybersecurity/react2shell/webfront-k-전용-시그니처-차단-사유-판정.md)
- [RSC-PIO-LOG / WEBFRONT-K 보안 로그, 접근 로그와 감사 로그의 확인 범위](../../../../L1/cybersecurity/react2shell/facts/webfront-k-보안-접근-감사-로그-범위.md)
- [RSC-PIO-APPLY / WEBFRONT-K 이중화 환경의 정책 적용 대상과 시점](../../../../L1/cybersecurity/react2shell/facts/webfront-k-이중화-장비의-정책-적용-시점.md)

---
id: RSC-PENTA-TRIAGE
level: L4
type: knowledge
domain: cybersecurity
entry_id: RSC-10
topic: RSC
origin: proposed
waf_vendor: Penta Security
task: triage
basis:
- RSC-PENTA-CHECK
- RSC-PENTA-LOG
- RSC-PENTA-POLICY
source_ids: []
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WAPPLES의 React2Shell 경보에서 탐지 구간과 요청 조치를 확인하는 절차

**발췌와 원래 탐지 구간을 분리해 기록한다.** 전달된 문구가 룰이 실제로 가리킨 부분인지 알기 전에는 일치값으로 인용하지 않는다. `RSC-PENTA-CHECK`에 따라 같은 요청과 같은 입력을 순서대로 확인한다.

## 1. 지식과 사건 자료 선택

`read_event` 또는 경보에서 서비스, 시간대, 메서드, 경로, 요청 식별 정보와 조치를 읽는다. 사전 조회한 Penta Security 경로가 맞으면 재사용한다. 직접 탐색할 때는 공개 제품과 CVE 단서로 `explore_catalog`를 조회한 뒤 `RSC-10`에서 `trace_basis`로 좁힌다. `read_source`에서 `PENTA-LOG`의 탐지 근거와 표시 방식의 범위를 확인한다.

## 2. 요청과 탐지 상세 연결

1. Control Center 자료가 있으면 기간과 URI로 후보를 좁힌다. 같은 요청을 구분할 수 있는 전달 기록을 대조한 뒤 일치하는 탐지 상세만 남긴다. 식별 정보가 충돌하면 해당 행을 분리한다.
2. 탐지 구간과 사유를 룰별로 묶는다. `read_request_evidence`에서 보관한 표현과 필드의 경계를 확인한다. 요약에서 위치가 사라졌으면 `read_collection_history`가 제공하는 수집 범위를 살핀다. 문자 위치가 바뀌었는지 확인할 변환 기록은 별도로 요청한다. (`RSC-PENTA-LOG`)
3. 당시 보안 정책의 대응 수위와 실제 조치를 확인한다. `lookup_rule_registry`는 제공된 규칙과 정책 버전을 대조하는 데 사용한다. 대응 수위나 요청별 조치까지 조회했다고 쓰지 않는다. (`RSC-PENTA-POLICY`)

## 3. 입력의 동작과 인계 범위

`read_asset_context`와 `read_correlated_events`가 있다면 당시 명세와 처리 관측이 같은 입력을 가리키는지 확인한다. 서로 다른 입력이면 자료를 합치지 않고 각각의 용도를 검토한다. `RSC-10`의 기준에 따라 요청 판단과 운영 영향을 따로 남긴다.

위치가 불분명하면 수집 담당자에게 해당 요청의 원래 표시 구간과 탐지 사유를, 조치가 불분명하면 정책 담당자에게 당시 설정과 룰별 처리 내역을 요청하도록 인계한다. 자료를 받을 수 없으면 그 한계와 결론을 바꿀 항목을 기록하고 반복 조회를 멈춘다.

## 공통 업무로 돌아가기

[공통 경보 분석 절차 / RSC-10](공통-요청과-서버-영향-근거-확인.md)

## 근거와 출처

- [RSC-PENTA-CHECK / WAPPLES의 React2Shell 탐지 구간과 서버가 처리한 입력을 대조하는 기준](../../../../L3/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력-비교.md)
- [RSC-PENTA-LOG / WAPPLES Control Center의 탐지 구간과 탐지 근거](../../../../L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md)
- [RSC-PENTA-POLICY / WAPPLES 룰 적용 여부와 대응 수위의 의미](../../../../L1/cybersecurity/react2shell/facts/wapples-규칙-적용과-대응-수위.md)

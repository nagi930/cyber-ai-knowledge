---
id: RSC-PENTA-FLOW
level: L2
type: knowledge
domain: cybersecurity
tags: [제품 해석]
topic: RSC
origin: public_summary
waf_vendor: Penta Security
basis:
- RSC-PENTA-TOPIC
- RSC-PENTA-LOG
- RSC-PENTA-POLICY
- RSC-7
source_ids:
- PENTA-LOG
- PENTA-RSC
- PENTA-COCEP
- PENTA-FAQ
- REACT
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WAPPLES 탐지 구간과 서버가 처리한 입력의 연결 원리

**탐지 화면에 표시되는 위치와 서버가 해석한 값은 서로 다른 단계에서 만들어진다.** 요청의 일부분만 남아 있으면 장비가 지목한 부분과 서버가 처리한 부분이 일치하는지부터 확인해야 한다.

## 요청에서 탐지 상세로 이어지는 과정

WAPPLES는 COCEP 엔진으로 요청을 분석한다. Control Center에서는 URI 등으로 관련 요청을 좁힌 뒤 탐지 구간과 근거를 볼 수 있다. 같은 주소를 여러 요청이 사용하므로 검색 결과의 행과 실제 조사 대상이 같은지 먼저 구분한다. 공개 제품 설명은 내부 검사 순서나 특정 취약점에 대한 개별 룰의 조건까지 명시하지 않는다. (`PENTA-COCEP`, `PENTA-LOG`, `RSC-PENTA-LOG`)

## 표시된 위치를 서버의 입력에 연결하는 과정

1. **요청의 범위** — 한 요청에는 여러 입력이 들어갈 수 있다. 동일한 요청이라고 확인해도 어느 입력을 탐지했는지는 아직 정해지지 않는다.
2. **입력의 경계** — 표시본이 원문에서 잘리거나 변환되면 글자의 상대 위치가 바뀔 수 있다. 원래 탐지 구간이 어느 필드 안에 있는지 확인할 때는 같은 표현의 자료를 대조해야 한다.
3. **입력의 의미** — 서버는 해당 기능의 명세에 따라 값을 문자열로 사용하거나 작업 선택에 쓸 수 있다. RSC 경로라면 호출 정보와 인수를 복원하는 단계도 구별한다. 탐지 화면의 강조 표시만으로 어느 동작이 일어났는지 알 수 없다. (`RSC-7`, `REACT`)

## 탐지에서 조치로 이어지는 조건

룰의 적용 여부와 대응 수위는 정책에서 정한다. 같은 요청을 여러 룰이 탐지하면 한 룰의 표시 구간과 다른 룰에 의한 차단이 함께 남을 수 있다. 해당 룰에 따른 차단을 확인하려면 그 룰의 당시 설정과 요청별 조치가 연결돼야 한다. (`PENTA-FAQ`, `RSC-PENTA-POLICY`)

펜타시큐리티의 취약점 해설은 서버 구성 조사에 참고한다. 그 설명으로 탐지 구간이나 룰을 임의로 채울 수 없다. (`PENTA-RSC`, `RSC-PENTA-TOPIC`)

## 근거와 출처

- [RSC-PENTA-TOPIC / 펜타시큐리티의 React2Shell 해설과 WAPPLES 탐지 정보의 적용 범위](../../../L1/cybersecurity/react2shell/facts/펜타시큐리티-취약점-해설의-적용-범위.md)
- [RSC-PENTA-LOG / WAPPLES Control Center의 탐지 구간과 탐지 근거](../../../L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md)
- [RSC-PENTA-POLICY / WAPPLES 룰 적용 여부와 대응 수위의 의미](../../../L1/cybersecurity/react2shell/facts/wapples-규칙-적용과-대응-수위.md)
- [RSC-7 / React2Shell의 서버 함수 요청 처리 원리와 관측 한계](서버-함수의-요청-처리와-관측-한계.md)
- [PENTA-LOG / WAPPLES Control Center의 탐지 구간과 근거 표시](../../../sources/PENTA-LOG.md)
- [PENTA-RSC / 펜타시큐리티의 React2Shell 영향 분석](../../../sources/PENTA-RSC.md)
- [PENTA-COCEP / WAPPLES 논리 기반 탐지 엔진의 역할](../../../sources/PENTA-COCEP.md)
- [PENTA-FAQ / WAPPLES 보안 정책의 룰 적용 여부와 대응 수위](../../../sources/PENTA-FAQ.md)
- [REACT / React Server Components 보안 공지](../../../sources/REACT.md)

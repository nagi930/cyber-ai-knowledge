---
id: RSC-PENTA-TOPIC
level: L1
type: 주제 해설
topic: RSC
origin: public_summary
waf_vendor: Penta Security
mentions:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- PENTA-RSC
- PENTA-COCEP
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# 펜타시큐리티의 React2Shell 해설과 WAPPLES 규칙 식별 범위

펜타시큐리티의 2025년 12월 30일 글은 **어떤 서비스가 영향을 받을 수 있는지 조사할 출발점**이다. React 서버 컴포넌트(RSC)를 쓰는 서비스와 관련 패키지를 찾아 패치 여부를 확인할 이유를 설명한다. 이 글에서 현장 WAPPLES 룰과 일대일로 대조할 전용 번호는 확인되지 않는다. (`PENTA-RSC`)

## 취약점 이름이 경보에 붙은 경위

분석자가 `CVE-2025-55182`를 적어 둔 합성 경보를 보자. 이 값으로 React의 초기 영향 공지에서 패키지와 버전을 찾을 수 있다. 어느 룰이 작동했는지 확인하려면 경보가 생성될 때 제품이 남긴 탐지 근거와 룰 정보를 따로 받아야 한다. (`RSC-5`)

WAPPLES 제품 설명은 요청을 논리적으로 분석하는 엔진을 COCEP이라고 소개한다. 엔진 이름이나 해설의 제목만으로 특정 룰이 전용인지, 그 룰이 이번 요청을 막았는지 알 수 없다. 전용 번호가 공개 자료에 보이지 않는다는 이유로 탐지할 수 없다고 단정하는 것도 근거가 없다. (`PENTA-COCEP`)

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [PENTA-RSC / 펜타시큐리티의 React2Shell 영향 분석](../../sources/PENTA-RSC.md)
- [PENTA-COCEP / WAPPLES 논리 기반 탐지 엔진의 역할](../../sources/PENTA-COCEP.md)

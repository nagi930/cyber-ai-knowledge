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
version: 0.10.0
updated: '2026-12-22'
---

# 펜타시큐리티의 React2Shell 해설과 WAPPLES 탐지 정보의 적용 범위

펜타시큐리티의 2025년 12월 30일 React2Shell 해설은 CVE-2025-55182와 React 서버 컴포넌트(RSC)의 관계를 설명한다. 대응 부분에서 RSC를 사용하는 서비스와 관련 구성 요소를 파악할 필요성을 다룬다. **이 해설로 조사할 취약점을 식별할 수 있지만 개별 WAPPLES 룰의 번호는 확인할 수 없다.** (`PENTA-RSC`)

## 취약점 정보와 제품의 검사 방식

WAPPLES 제품 소개는 COCEP을 요청을 논리적으로 분석하는 엔진으로 설명한다. 엔진은 요청을 분석하는 방식의 이름이다. 특정 경보에서 어떤 룰이 어느 입력을 지목했는지까지 알려 주지 않는다. 확인한 자료에 전용 번호가 없는 경우에도 탐지 가능 여부를 이 사실만으로 단정할 수 없다. (`PENTA-COCEP`)

## 자산 조사에서의 사용 범위

취약점 번호에 대응하는 패키지와 최초 영향 버전은 React 공지에서 확인한다. 제품의 탐지명이나 분석자가 붙인 분류에는 서비스의 실제 의존성 정보가 없다. 적용 여부는 당시 배포본에서 사용한 패키지와 RSC 지원 상태를 대조해야 한다. (`RSC-5`)

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [PENTA-RSC / 펜타시큐리티의 React2Shell 영향 분석](../../sources/PENTA-RSC.md)
- [PENTA-COCEP / WAPPLES 논리 기반 탐지 엔진의 역할](../../sources/PENTA-COCEP.md)

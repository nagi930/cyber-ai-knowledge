---
id: RSC-PIO-NOTICE
level: L1
type: knowledge
domain: cybersecurity
tags: [제품 공지]
topic: RSC
origin: public_summary
waf_vendor: PIOLINK
mentions:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- PIO-RSC
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WEBFRONT-K의 React2Shell 전용 시그니처 배포 범위

파이오링크는 2025년 12월 5일 WEBFRONT-K에 React 및 Next.js 원격 코드 실행 취약점 대응용 시그니처를 긴급 배포했다고 발표했다. 시그니처는 요청에서 알려진 공격의 특징을 찾는 검사 기준이다. 발표 첫 문단에서 대상 제품을, 방어 기능 설명에서 비정상적인 React 서버 컴포넌트(RSC) 요청 탐지와 악성 입력 차단이라는 목적을 확인할 수 있다. (`PIO-RSC`)

## 공지로 확인할 수 있는 식별 범위

발표의 제품명과 취약점 설명은 전용 시그니처의 배포 사실을 뒷받침한다. 게시물 주소의 `idx=889`는 기사를 조회하는 값이다. 본문에는 개별 장비의 규칙 대장과 직접 대조할 시그니처 전체 번호가 명시돼 있지 않다. 이 자료의 적용 범위를 제품명이 비슷한 다른 모델로 확대할 수 없다.

## 발표일과 현장 적용일의 구분

공급자 발표는 각 서비스에서 시그니처를 사용하기 시작한 날짜를 제공하지 않는다. 서비스를 보호한 장비의 갱신 이력과 서비스 정책에서 그 시점을 확인해야 한다. 서버 패키지의 영향 범위는 별도로 React 공지에서 확인한다. (`RSC-5`)

## 근거와 출처

- [RSC-5 / React2Shell 최초 공지의 영향 패키지와 버전 (CVE-2025-55182)](../vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md)
- [PIO-RSC / 파이오링크의 WEBFRONT-K 긴급 배포 발표](../../../../sources/PIO-RSC.md)

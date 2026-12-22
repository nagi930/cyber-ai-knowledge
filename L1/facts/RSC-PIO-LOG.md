---
id: RSC-PIO-LOG
level: L1
type: 수집 범위
topic: RSC
origin: public_summary
waf_vendor: PIOLINK
mentions:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- PIO-WFK
status: draft
version: 0.7.0
updated: '2026-12-22'
---

# WEBFRONT-K의 탐지 방식과 경보 출처

제품 소개는 시그니처 검사와 행위 기반 탐지를 함께 설명하고 로그 분석과 보고 기능을 제시한다. 따라서 하나의 제품명 아래에서도 관측 방식이 다를 수 있다.

탐지 통계와 요청 단위의 위반 기록은 구분한다. 이 소개에는 특정 요청의 원문과 시그니처별 일치값을 외부 수집기가 전부 보존한다는 설명이 없다. RSC와 관련된 경보를 검토할 때도 같은 제한을 적용한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [PIO-WFK / WEBFRONT-K의 탐지 방식과 로그 분석 기능](../../sources/PIO-WFK.md)

---
id: CRS-941100
level: L1
type: waf-signature
domain: cybersecurity
topic: XSS
origin: public_summary
waf_vendor: OWASP CRS
group: REQUEST-941-APPLICATION-ATTACK-XSS
edition: v4.10.0
signature: '941100'
field: 일치 변수는 경보에서 확인
cves: []
basis: []
source_ids:
- CRS-941
- CRS-GROUP
- CRS-SCORE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# OWASP CRS의 libinjection 기반 XSS 탐지 범위 (941100)

**검사 대상**  일치 변수는 경보에서 확인

libinjection 기반 XSS 탐지 규칙이다. 이상 점수 방식에서는 개별 규칙의 일치와 누적 점수에 따른 처리를 구분한다. 적용 중인 배포판과 규칙 버전을 확인한다.

## 근거와 출처

- [CRS-941 / v4.10.0 / REQUEST-941-APPLICATION-ATTACK-XSS.conf](../../../../sources/CRS-941.md)
- [CRS-GROUP / 규칙 파일별 분류](../../../../sources/CRS-GROUP.md)
- [CRS-SCORE / Anomaly Scoring](../../../../sources/CRS-SCORE.md)

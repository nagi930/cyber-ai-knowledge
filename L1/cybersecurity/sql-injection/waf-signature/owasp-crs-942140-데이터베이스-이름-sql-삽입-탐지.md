---
id: CRS-942140
level: L1
type: waf-signature
domain: cybersecurity
topic: SQLI
origin: public_summary
waf_vendor: OWASP CRS
group: REQUEST-942-APPLICATION-ATTACK-SQLI
edition: v4.10.0
signature: '942140'
field: 일치 변수는 경보에서 확인
cves: []
basis: []
source_ids:
- CRS-942
- CRS-GROUP
- CRS-SCORE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# OWASP CRS의 데이터베이스 이름 관련 SQL 삽입 탐지 범위 (942140)

**검사 대상**  일치 변수는 경보에서 확인

데이터베이스 이름 관련 SQL 삽입 탐지 규칙이다. 이상 점수 방식에서는 개별 규칙의 일치와 누적 점수에 따른 처리를 구분한다. 적용 중인 배포판과 규칙 버전을 확인한다.

## 근거와 출처

- [CRS-942 / v4.10.0 / REQUEST-942-APPLICATION-ATTACK-SQLI.conf](../../../../sources/CRS-942.md)
- [CRS-GROUP / 규칙 파일별 분류](../../../../sources/CRS-GROUP.md)
- [CRS-SCORE / Anomaly Scoring](../../../../sources/CRS-SCORE.md)

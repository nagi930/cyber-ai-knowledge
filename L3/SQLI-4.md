---
id: SQLI-4
level: L3
type: 판단 기준
topic: SQLI
origin: proposed
basis:
- SQLI-1
- SQLI-2
- SQLI-3
- SQLI-10
- AWS-SQLI-BODY
- AWS-SQLI-QUERYARGUMENTS
- AWS-SQLI-COOKIE
- CRS-942100
- CRS-942140
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# SQL 삽입 / 판단 기준

일치한 값이 요청에서 맡은 역할과 주변 문맥을 본다. 검색어로 입력한 SQL 강의 제목이 다른 필드와도 맞으면 정상 사용을 지지한다. 값의 구조와 요청 동작이 질의 조작 시도를 뒷받침한다면 실행 결과가 없어도 공격 시도를 검토한다.

## 근거와 출처

- [SQLI-1 / SQL 검사의 쿼리와 본문 구분](../L1/facts/SQLI-1.md)
- [SQLI-2 / AWS WAF의 본문 검사 한도](../L1/facts/SQLI-2.md)
- [SQLI-3 / SQL 삽입 / 취약점 원리](../L2/SQLI-3.md)
- [SQLI-10 / Cloudflare SQL 삽입 탐지 이력](../L1/facts/SQLI-10.md)
- [AWS-SQLI-BODY / AWS WAF / SQLi_BODY](../L1/rules/aws/AWS-SQLI-BODY.md)
- [AWS-SQLI-QUERYARGUMENTS / AWS WAF / SQLi_QUERYARGUMENTS](../L1/rules/aws/AWS-SQLI-QUERYARGUMENTS.md)
- [AWS-SQLI-COOKIE / AWS WAF / SQLi_COOKIE](../L1/rules/aws/AWS-SQLI-COOKIE.md)
- [CRS-942100 / OWASP CRS / 942100](../L1/rules/crs/CRS-942100.md)
- [CRS-942140 / OWASP CRS / 942140](../L1/rules/crs/CRS-942140.md)

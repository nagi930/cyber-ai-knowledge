---
id: SQLI-8
level: L1
type: 영향 범위
topic: SQLI
origin: public_summary
basis: []
source_ids:
- CWE-89
- AWS-LOG
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# HTTP 입력과 실행된 SQL 사이의 경계

CWE-89에서 지적하는 경계는 외부 입력과 데이터베이스가 처리할 SQL 명령 사이에 있다. WAF 요청 로그 자체에는 애플리케이션이 생성한 SQL이 담긴다는 보장이 없다.

## 근거와 출처

- [CWE-89 / CWE-89 / 5.1](../../sources/CWE-89.md)
- [AWS-LOG / Log fields / ruleGroupList, ruleMatchDetails, oversizeFields](../../sources/AWS-LOG.md)

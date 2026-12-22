---
id: SQLI-1
level: L1
type: 규칙 식별
topic: SQLI
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-SQL
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# SQL 검사의 쿼리와 본문 구분

AWSManagedRulesSQLiRuleSet에서 SQLi_QUERYARGUMENTS는 쿼리 인수 값, SQLi_BODY는 요청 본문을 검사한다. 같은 이름의 필드가 두 위치에 있어도 일치 위치를 옮겨 해석할 수 없다.

## 근거와 출처

- [AWS-SQL / Use-case specific rule groups / SQL database](../../sources/AWS-SQL.md)

---
id: AWS-SQLI-COOKIE
level: L1
type: 제품 규칙
topic: SQLI
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesSQLiRuleSet
signature: SQLi_COOKIE
field: 쿠키
cves: []
basis: []
source_ids:
- AWS-SQL
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# AWS WAF / SQLi_COOKIE

**검사 대상**  쿠키

SQL 삽입 관련 패턴을 검사한다. 같은 단어가 다른 필드에 있더라도 일치 위치를 옮겨 해석할 수 없다.

## 근거와 출처

- [AWS-SQL / Use-case specific rule groups / SQL database](../../../sources/AWS-SQL.md)

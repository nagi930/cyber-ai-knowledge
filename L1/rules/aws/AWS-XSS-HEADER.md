---
id: AWS-XSS-HEADER
level: L1
type: 제품 규칙
topic: XSS
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesCommonRuleSet
signature: CrossSiteScripting_HEADER
field: 쿠키를 제외한 헤더 값
cves: []
basis: []
source_ids:
- AWS-BASE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# AWS WAF / CrossSiteScripting_HEADER

**검사 대상**  쿠키를 제외한 헤더 값

XSS에 연관된 패턴을 검사한다. 실제 웹 페이지의 출력 위치나 브라우저 실행 결과는 이 규칙으로 확인할 수 없다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../sources/AWS-BASE.md)

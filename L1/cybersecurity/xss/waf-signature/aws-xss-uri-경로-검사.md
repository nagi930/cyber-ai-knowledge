---
id: AWS-XSS-URIPATH
level: L1
type: waf-signature
domain: cybersecurity
topic: XSS
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesCommonRuleSet
signature: CrossSiteScripting_URIPATH
field: URI 경로
cves: []
basis: []
source_ids:
- AWS-BASE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 XSS 패턴 검사 범위 (URI 경로)

**검사 대상**  URI 경로

`CrossSiteScripting_URIPATH` 규칙은 XSS에 연관된 패턴을 검사한다. 실제 웹 페이지의 출력 위치나 브라우저 실행 결과는 이 규칙으로 확인할 수 없다. 이 규칙 그룹의 2.0 버전에서는 해당 규칙의 일치 상세가 로그에 채워지지 않는다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../../sources/AWS-BASE.md)

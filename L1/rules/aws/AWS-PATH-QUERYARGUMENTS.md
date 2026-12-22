---
id: AWS-PATH-QUERYARGUMENTS
level: L1
type: 제품 규칙
topic: PATH
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesCommonRuleSet
signature: GenericLFI_QUERYARGUMENTS
field: 쿼리 인수 값
cves: []
basis: []
source_ids:
- AWS-BASE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# AWS WAF / GenericLFI_QUERYARGUMENTS

**검사 대상**  쿼리 인수 값

로컬 파일 포함과 관련된 패턴을 검사하며 경로 탐색도 그 예에 해당한다. 대상 서버 종류나 실제 파일 열람을 확정할 수 없다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../sources/AWS-BASE.md)

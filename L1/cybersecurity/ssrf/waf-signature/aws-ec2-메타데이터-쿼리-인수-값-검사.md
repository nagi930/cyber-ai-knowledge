---
id: AWS-SSRF-QUERYARGUMENTS
level: L1
type: waf-signature
domain: cybersecurity
topic: SSRF
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesCommonRuleSet
signature: EC2MetaDataSSRF_QUERYARGUMENTS
field: 쿼리 인수 값
cves: []
basis: []
source_ids:
- AWS-BASE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 EC2 메타데이터 접근 패턴 검사 범위 (쿼리 인수 값)

**검사 대상**  쿼리 인수 값

`EC2MetaDataSSRF_QUERYARGUMENTS` 규칙은 EC2 인스턴스 메타데이터 접근 시도와 관련된 패턴을 검사한다. 다른 서비스의 SSRF나 서버의 실제 외부 연결을 확인한 것으로 해석하지 않는다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../../sources/AWS-BASE.md)

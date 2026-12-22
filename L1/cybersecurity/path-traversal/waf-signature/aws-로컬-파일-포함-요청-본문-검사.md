---
id: AWS-PATH-BODY
level: L1
type: waf-signature
domain: cybersecurity
topic: PATH
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesCommonRuleSet
signature: GenericLFI_BODY
field: 요청 본문
cves: []
basis: []
source_ids:
- AWS-BASE
- AWS-SIZE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 로컬 파일 포함 패턴 검사 범위 (요청 본문)

**검사 대상**  요청 본문

`GenericLFI_BODY` 규칙은 로컬 파일 포함과 관련된 패턴을 검사하며 경로 탐색도 그 예에 해당한다. 대상 서버 종류나 실제 파일 열람을 확정할 수 없다. 본문 한도 초과 시 Continue 정책에 따라 범위 안의 값만 검사한다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../../sources/AWS-BASE.md)
- [AWS-SIZE / Oversize handling options](../../../../sources/AWS-SIZE.md)

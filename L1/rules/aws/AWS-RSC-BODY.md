---
id: AWS-RSC-BODY
level: L1
type: 제품 규칙
topic: RSC
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesKnownBadInputsRuleSet
signature: ReactJSRCE_BODY
field: 요청 본문
cves:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- AWS-BASE
- AWS-SIZE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# AWS WAF / ReactJSRCE_BODY

**검사 대상**  요청 본문

CVE-2025-55182와 관련된 요청 본문 패턴을 검사한다. 대상 서버의 패키지나 코드 실행 여부는 별개다. 본문 한도 초과 시 Continue 정책에 따라 범위 안의 값만 검사한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../../cve/RSC-5.md)
- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../sources/AWS-BASE.md)
- [AWS-SIZE / Oversize handling options](../../../sources/AWS-SIZE.md)

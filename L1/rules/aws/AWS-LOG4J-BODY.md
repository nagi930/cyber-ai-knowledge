---
id: AWS-LOG4J-BODY
level: L1
type: 제품 규칙
topic: LOG4J
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesKnownBadInputsRuleSet
signature: Log4JRCE_BODY
field: 요청 본문
cves:
- CVE-2021-44228
- CVE-2021-45046
- CVE-2021-45105
basis:
- CVE-2021-44228
- CVE-2021-45046
- CVE-2021-45105
source_ids:
- AWS-BASE
- AWS-SIZE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# AWS WAF / Log4JRCE_BODY

**검사 대상**  요청 본문

Log4j 관련 패턴을 검사한다. AWS 문서는 서로 영향이 다른 세 CVE를 함께 참조한다. 한 건의 경보만으로 특정 CVE를 선택할 수 없다. 본문 한도 초과 시 Continue 정책에 따라 범위 안의 값만 검사한다.

## 근거와 출처

- [CVE-2021-44228 / Apache Log4j Core / CVE-2021-44228](../../cve/CVE-2021-44228.md)
- [CVE-2021-45046 / Apache Log4j Core / CVE-2021-45046](../../cve/CVE-2021-45046.md)
- [CVE-2021-45105 / Apache Log4j Core / CVE-2021-45105](../../cve/CVE-2021-45105.md)
- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../sources/AWS-BASE.md)
- [AWS-SIZE / Oversize handling options](../../../sources/AWS-SIZE.md)

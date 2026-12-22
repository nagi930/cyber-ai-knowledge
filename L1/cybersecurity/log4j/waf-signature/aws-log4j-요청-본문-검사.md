---
id: AWS-LOG4J-BODY
level: L1
type: waf-signature
domain: cybersecurity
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
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 Log4j 패턴 검사 범위 (요청 본문)

**검사 대상**  요청 본문

`Log4JRCE_BODY` 규칙은 Log4j 관련 패턴을 검사한다. AWS 문서는 서로 영향이 다른 세 CVE를 함께 참조한다. 한 건의 경보만으로 특정 CVE를 선택할 수 없다. 본문 한도 초과 시 Continue 정책에 따라 범위 안의 값만 검사한다.

## 근거와 출처

- [CVE-2021-44228 / Log4j Core의 JNDI 조회와 영향 대상 (CVE-2021-44228)](../vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md)
- [CVE-2021-45046 / Log4j Core 2.15.0의 수정이 불충분했던 로그 설정 (CVE-2021-45046)](../vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md)
- [CVE-2021-45105 / Log4j Core 재귀 조회로 인한 서비스 거부 조건 (CVE-2021-45105)](../vulnerability-advisory/log4j-core-cve-2021-45105-재귀-조회.md)
- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../../sources/AWS-BASE.md)
- [AWS-SIZE / Oversize handling options](../../../../sources/AWS-SIZE.md)

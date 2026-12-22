---
id: CF-LOG4J-URL
level: L1
type: waf-signature
domain: cybersecurity
topic: LOG4J
origin: public_summary
waf_vendor: Cloudflare
group: Cloudflare Managed Ruleset
edition: 2021년 대응 공지
signature: 5f6744fa026a4638bda5b3d7d5e015dd
field: URL
cves:
- CVE-2021-44228
- CVE-2021-45046
basis:
- CVE-2021-44228
- CVE-2021-45046
source_ids:
- CF-LOG4J
- CF-LOG4J-2
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# Cloudflare의 URL 검사 범위와 Log4j 취약점 구분의 한계

**검사 대상**  URL

Cloudflare는 최초 Log4j 대응 규칙을 후속 CVE에도 연결했다. 한 규칙의 일치만으로 어느 취약점이 환경에 존재하는지 판별할 수 없다.

## 근거와 출처

- [CVE-2021-44228 / Log4j Core의 JNDI 조회와 영향 대상 (CVE-2021-44228)](../vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md)
- [CVE-2021-45046 / Log4j Core 2.15.0의 수정이 불충분했던 로그 설정 (CVE-2021-45046)](../vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md)
- [CF-LOG4J / Log4j 초기 대응](../../../../sources/CF-LOG4J.md)
- [CF-LOG4J-2 / Log4j 후속 공지](../../../../sources/CF-LOG4J-2.md)

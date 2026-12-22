---
id: CF-LOG4J-HEADER
level: L1
type: 제품 규칙
topic: LOG4J
origin: public_summary
waf_vendor: Cloudflare
group: Cloudflare Managed Ruleset
edition: 2021년 대응 공지
signature: 6b1cc72dff9746469d4695a474430f12
field: 헤더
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
version: 0.2.0
updated: '2026-12-22'
---

# Cloudflare / 6b1cc72dff9746469d4695a474430f12

**검사 대상**  헤더

Cloudflare는 최초 Log4j 대응 규칙을 후속 CVE에도 연결했다. 한 규칙의 일치만으로 어느 취약점이 환경에 존재하는지 판별할 수 없다.

## 근거와 출처

- [CVE-2021-44228 / Apache Log4j Core / CVE-2021-44228](../../cve/CVE-2021-44228.md)
- [CVE-2021-45046 / Apache Log4j Core / CVE-2021-45046](../../cve/CVE-2021-45046.md)
- [CF-LOG4J / Log4j 초기 대응](../../../sources/CF-LOG4J.md)
- [CF-LOG4J-2 / Log4j 후속 공지](../../../sources/CF-LOG4J-2.md)

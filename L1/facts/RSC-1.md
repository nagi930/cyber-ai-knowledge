---
id: RSC-1
level: L1
type: 규칙 식별
topic: RSC
origin: public_summary
waf_vendor: Cloudflare
mentions:
- CVE-2025-55182
basis: []
source_ids:
- CF-1202
- CF-1203
- CF-1210
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Cloudflare의 React 규칙 변경 이력

2025-12-03 Cloudflare 공지는 CVE-2025-55182와 Managed Ruleset의 …5fb92fba, Free Ruleset의 …99702280을 연결했다. 전날 도입된 규칙의 설명 변경으로 탐지 로직은 유지됐다. 12월 10일에 개선된 …15fce168은 별도 규칙이다. 표기된 값은 전체 ID의 끝자리다.

## 근거와 출처

- [CVE-2025-55182 / React Server Components](../cve/RSC-5.md)
- [CF-1202 / RCE Generic 규칙 도입](../../sources/CF-1202.md)
- [CF-1203 / React 규칙 설명 변경](../../sources/CF-1203.md)
- [CF-1210 / React 추가 규칙 개선](../../sources/CF-1210.md)

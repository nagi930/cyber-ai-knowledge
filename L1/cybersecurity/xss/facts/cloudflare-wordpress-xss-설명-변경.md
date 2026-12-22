---
id: XSS-10
level: L1
type: knowledge
domain: cybersecurity
tags: [변경 이력]
topic: XSS
origin: public_summary
waf_vendor: Cloudflare
mentions:
- CVE-2026-64638
basis: []
source_ids:
- CF-WP
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# Cloudflare의 WordPress XSS 설명 변경

관리형 규칙 …9c6dff1c와 무료 규칙 …9ab5ed95의 설명에 CVE-2026-64638이 추가됐다. 이 변경은 메타데이터를 대상으로 했다. 두 끝자리는 검색용 참조다. CF-WP 공지의 취약점 설명은 사용자의 명시적 상호작용이 필요하다고 밝힌다. 규칙 일치만으로 해당 상호작용을 입증하지 못한다.

## 근거와 출처

- [CVE-2026-64638 / WordPress](../vulnerability-advisory/wordpress-cve-2026-64638-로그인-화면.md)
- [CF-WP / WordPress XSS 규칙 변경](../../../../sources/CF-WP.md)

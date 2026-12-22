---
id: RSC-3
level: L1
type: 수집 범위
topic: RSC
origin: public_summary
waf_vendor: Cloudflare
basis: []
source_ids:
- CF-LOG
- CF-MATCH
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Cloudflare 일치 문자열의 보관 범위

Cloudflare의 Payload Logging은 기능을 켠 뒤에 발생한 지원 규칙의 일치만 기록한다. 같은 필드의 마지막 일치가 남을 수 있고, 일치 문자열 양쪽 문맥은 각각 최대 15바이트다.

## 근거와 출처

- [CF-LOG / Payload logging / Supported rules](../../sources/CF-LOG.md)
- [CF-MATCH / Logpush / 일치 내용 구조](../../sources/CF-MATCH.md)

---
id: RSC-1
level: L1
type: knowledge
domain: cybersecurity
tags: [규칙 식별]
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
version: 0.11.0
updated: '2026-12-22'
---

# Cloudflare의 React2Shell 규칙 변경 이력

2025-12-03 Cloudflare 공지는 CVE-2025-55182와 Managed Ruleset의 …5fb92fba, Free Ruleset의 …99702280을 연결했다. 전날 도입된 규칙의 설명 변경으로 탐지 로직은 유지됐다. 12월 10일에 개선된 …15fce168은 별도 규칙이다. 표기된 값은 전체 ID의 끝자리다.

## 시점과 식별자에 따른 해석

| 확인 자료 | 확인할 수 있는 관계 | 남는 질문 |
| --- | --- | --- |
| `CF-1202`의 Managed Ruleset 행 | 당시 `…5fb92fba`가 범용 프레임워크 규칙으로 새로 소개됐다. | 고객이 해당 시각에 어떤 판본과 예외를 적용했는가? |
| `CF-1203`의 두 규칙 집합 | Managed와 Free가 각각 서로 다른 ID 끝자리를 사용한다. 설명에 CVE가 추가됐다. | 경보가 어느 집합의 어느 전체 규칙 ID를 가리키는가? |
| `CF-1210`의 `…15fce168` 행 | 이후 개선 공지에 별개의 ID가 등장한다. | 이전 사건에 그 변경을 소급할 근거가 있는가? |

12월 5일 사건이라면 이후 발표된 개선을 당시 규칙의 동작으로 설명할 수 없다. 또한 이름이 바뀌기 전과 후에 같은 출력이 관측됐다는 사실은 12월 3일의 설명 변경과 양립한다. 어느 시점이든 개별 요청에서 일치한 필드와 값은 별도 기록이 필요하다.

## 근거와 출처

- [CVE-2025-55182 / React Server Components](../vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md)
- [CF-1202 / RCE Generic 규칙 도입](../../../../sources/CF-1202.md)
- [CF-1203 / React 규칙 설명 변경](../../../../sources/CF-1203.md)
- [CF-1210 / React 추가 규칙 개선](../../../../sources/CF-1210.md)

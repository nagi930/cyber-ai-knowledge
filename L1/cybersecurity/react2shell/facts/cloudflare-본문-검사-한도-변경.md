---
id: RSC-4
level: L1
type: knowledge
domain: cybersecurity
tags: [변경 이력]
topic: RSC
origin: public_summary
waf_vendor: Cloudflare
basis: []
source_ids:
- CF-1205A
- CF-1205B
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# Cloudflare의 React2Shell 대응 당시 요청 본문 검사 한도 변경 이력

Cloudflare는 2025-12-05 모든 요금제에 검사 한도를 1 MB로 확대한다고 발표했으나 오탐 증가 이후 조정했다. 당시 Enterprise 기본 상한은 128 KB로 복원됐다. 이력과 경보 당시의 설정을 구분한다.

## 검사 범위와 보관 범위의 차이

`CF-1205A`의 본문 끝에 후속 조정 안내가 있다. `CF-1205B`는 일괄 확대 과정에서 기존 관리형 규칙의 오탐 증가가 관찰됐고 이후 조정됐다고 설명한다. 이 제품 차원의 관찰은 특정 경보의 오탐 근거로 쓸 수 없다.

같은 날짜라도 공지일만으로 고객 구역에 어느 시각에 어떤 상한이 적용됐는지 확정할 수 없다. 당시 플랜과 구역별 설정 이력, 요청 크기가 있어야 검사 가능 범위를 좁힐 수 있다. 관제 화면에 몇 글자만 표시된다는 사실은 보관 또는 표시 범위에 관한 관측이다. WAF가 그만큼만 검사했다거나 뒤쪽까지 모두 검사했다고 단정할 수 없다.

## 근거와 출처

- [CF-1205A / 요청 검사 범위 확대 공지](../../../../sources/CF-1205A.md)
- [CF-1205B / 요청 검사 범위 재조정](../../../../sources/CF-1205B.md)

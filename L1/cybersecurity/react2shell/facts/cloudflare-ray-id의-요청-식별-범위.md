---
id: RSC-RAY
level: L1
type: knowledge
domain: cybersecurity
tags: [요청 식별]
topic: RSC
origin: public_summary
waf_vendor: Cloudflare
basis: []
source_ids:
- CF-RAY
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# Cloudflare Ray ID의 요청 식별 범위

Cloudflare는 요청을 추적할 때 Ray ID를 제공하지만 서로 다른 요청에 같은 값이 부여될 수 있다고 설명한다. 이 값은 관련 기록을 찾는 검색 단서다. 전 구간에서 요청 한 건을 유일하게 식별한다는 보장은 없다. (`CF-RAY`, 도입부)

## 요청 연결의 한계

같은 Ray ID를 가진 보관본이 여러 건이면 호스트와 경로, 메서드, 관측 시각과 시간대, 수집 위치를 대조한다. 중간 장비에서 경로가 바뀌었다면 변경 전후를 잇는 기록이 필요하다. 같은 요청이라는 연결을 확인하지 못한 자료에서 본문이나 처리 결과를 가져오면 다른 요청의 동작을 잘못 귀속할 수 있다.

## 근거와 출처

- [CF-RAY / Cloudflare Ray ID의 식별 범위](../../../../sources/CF-RAY.md)

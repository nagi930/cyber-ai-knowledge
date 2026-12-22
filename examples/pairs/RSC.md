---
id: demo-rsc-017
type: 합성 비교 사례
topic: RSC
group_id: demo-rsc-017
synthetic: true
fixed:
  vendor: Cloudflare
  ruleset: Cloudflare Managed Ruleset
  reference: CVE-2025-55182
  mapping: 규칙 대장에서 전체 ID와 시점을 확인했다고 가정
  request_time: '2025-12-05T10:14:00+09:00'
  request_excerpt: POST /profile, displayName=Kim
  action: D
  action_meaning: 차단
  store_id: demo-store-p
  backfill: false
  match_location: null
variant_field: collector_started_at
vary: 관제 저장소의 일치값 수집 시작 시각
variants:
- '2025-12-05T11:00:00+09:00'
- '2025-12-05T09:00:00+09:00'
status: draft
version: 0.4.0
updated: '2026-12-22'
---

# React2Shell / 관제 저장소의 일치값 수집 시작 시각

`collector_started_at`은 이 저장소가 일치값을 받기 시작한 시각이다. `backfill: false`는 해당 저장소가 수집 전 자료를 따로 가져오지 않았다는 합성 설정이다. 두 입력에서 수집 시작 시각만 변경한다. 두 변형은 같은 사건 그룹에 속한다. 실제 고객에게서 수집한 기록은 포함하지 않는다.

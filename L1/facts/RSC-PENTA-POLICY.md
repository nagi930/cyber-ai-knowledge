---
id: RSC-PENTA-POLICY
level: L1
type: 정책 설정
topic: RSC
origin: public_summary
waf_vendor: Penta Security
basis: []
source_ids:
- PENTA-FAQ
- PENTA-LOG
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WAPPLES에서 탐지한 룰과 차단을 결정한 정책

펜타시큐리티의 WAPPLES FAQ에 따르면 관리자는 **룰을 적용할지와 어느 수위로 대응할지를 정한다.** 따라서 룰이 탐지 상세에 보인다는 사실과 그 룰 때문에 차단됐다는 주장은 필요한 근거가 다르다. (`PENTA-FAQ`)

## 하나의 요청에서 두 룰을 확인한 예

다음은 정책을 설명하는 합성 사례다. 두 룰의 이름은 설명용이다. 같은 요청에서 A와 B의 탐지 근거가 보이고 최종 결과는 차단이다. 당시 정책에서 A는 탐지만 하고 B는 차단할 수 있었다고 가정한다. 화면에서 A가 표시한 문구를 읽을 수 있어도 이 설정이라면 A가 차단했다고 쓸 수 없다.

B가 실제로 막았다고 쓰려면 B의 조치가 그 요청에 기록됐는지도 확인한다. 감사 기록으로 정책 변경 시점을 좁히고 해당 시각에 적용한 설정과 요청별 결과를 대조한다. 관리 화면의 현재 설정이 그때와 같다는 보장은 없다. (`PENTA-LOG`)

## 근거와 출처

- [PENTA-FAQ / WAPPLES 보안 정책의 룰 적용 여부와 대응 수위](../../sources/PENTA-FAQ.md)
- [PENTA-LOG / WAPPLES Control Center의 탐지 구간과 근거 표시](../../sources/PENTA-LOG.md)

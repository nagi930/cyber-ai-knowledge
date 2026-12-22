---
id: RSC-PENTA-POLICY
level: L1
type: knowledge
domain: cybersecurity
tags: [정책 설정]
topic: RSC
origin: public_summary
waf_vendor: Penta Security
basis: []
source_ids:
- PENTA-FAQ
- PENTA-LOG
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WAPPLES 룰 적용 여부와 대응 수위의 의미

펜타시큐리티의 FAQ는 WAPPLES 정책을 설정할 때 **각 룰을 적용할지와 그 룰에 어떤 수위로 대응할지를 정한다**고 설명한다. 사용하도록 선택된 룰이라고 해서 모든 일치 요청을 차단하는 것으로 해석할 수 없다. (`PENTA-FAQ`, 보안 정책과 대응 수위 설명)

## 정책에서 정한 동작과 요청에 남은 결과

룰의 적용 여부는 어떤 검사를 사용할지 정한다. 대응 수위는 검사가 일치했을 때 어떤 처리를 하도록 정했는지 설명한다. 실제 요청에서 발생한 일을 확인하려면 그 시점에 적용된 정책과 개별 탐지 근거, 최종 조치의 관계를 대조해야 한다.

Control Center 제품 소개는 탐지 로그와 감사 로그를 구분한다. 감사 기록은 정책을 바꾼 시점을 좁힐 때 참고할 수 있지만, 개별 룰의 과거 설정과 요청별 조치가 항상 같은 화면에 남는다는 내용까지 제공하지는 않는다. 현재 설정만 확보한 경우에는 과거 정책에 대한 근거가 별도로 필요하다. (`PENTA-LOG`)

## 근거와 출처

- [PENTA-FAQ / WAPPLES 보안 정책의 룰 적용 여부와 대응 수위](../../../../sources/PENTA-FAQ.md)
- [PENTA-LOG / WAPPLES Control Center의 탐지 구간과 근거 표시](../../../../sources/PENTA-LOG.md)

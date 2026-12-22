---
id: RSC-RAY
level: L1
type: 요청 식별
topic: RSC
origin: public_summary
waf_vendor: Cloudflare
basis: []
source_ids:
- CF-RAY
status: draft
version: 0.5.0
updated: '2026-12-22'
---

# 같은 Ray ID에 여러 요청이 대응할 수 있는 이유

Cloudflare의 `CF-RAY` 도입부는 서로 다른 요청에 같은 Ray ID가 부여될 수 있다고 명시한다. 이를 이용해 WAF와 다른 보관소의 후보를 좁힐 수 있다. 값이 같다는 사실만으로 한쪽의 요청 본문을 다른 쪽의 원본으로 확정할 수는 없다.

가령 합성 관제 기록 두 개에 동일한 값이 보이고 하나는 프로필 변경, 다른 하나는 설정 변경이라면 두 작업을 합쳐 하나의 요청으로 재구성할 근거가 없다. 호스트와 경로, 시각, 수집 경로가 서로 맞는지 확인할 자료가 필요하다. 이 예는 유일성 한계를 설명하기 위한 가정이며 특정 제품의 충돌 빈도나 실제 사건을 뜻하지 않는다.

## 근거와 출처

- [CF-RAY / Cloudflare Ray ID](../../sources/CF-RAY.md)

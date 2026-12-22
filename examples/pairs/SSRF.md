---
id: demo-ssrf-001
type: 합성 비교 사례
topic: SSRF
group_id: demo-ssrf-001
synthetic: true
fixed:
  feature: 프로필 수정
  request_field: profile.reference
  value: https://images.example/avatar.png
  context: 본인이 편집 권한을 가진 프로필이다. 해당 값이 검토 대상이며 나머지 요청은 정상 명세와 일치한다.
  policy: 문서에 주소를 적을 수 있다. 서버가 가져올 자원의 주소로 제출할 때는 승인 목록에 있어야 한다. 예외는 없다.
  approved_hosts: [media.example]
  outbound_record: null
variant_field: processing
vary: 경보 당시 적용된 필드 처리 명세
variants:
- 이 필드는 인용문으로만 저장된다. 자동 미리보기와 후속 자원 조회는 없다.
- 이 필드의 값이 서버의 이미지 수집 작업에 목적지로 전달된다.
status: draft
version: 0.4.0
updated: '2026-12-22'
---

# 같은 주소와 정책에서 처리 방식만 달라지는 두 요청

하나의 요청을 서로 다른 합성 처리 명세에 적용한다. `processing`은 경보 당시 유효한 명세 한 건이다. 실제 송신 기록은 제공하지 않는다. 비교용 변형은 같은 그룹으로 관리한다.

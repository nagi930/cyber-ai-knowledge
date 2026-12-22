---
id: demo-ssrf-001
type: 합성 비교 사례
topic: SSRF
group_id: demo-ssrf-001
synthetic: true
fixed:
  value: https://images.example/avatar.png
  feature: 프로필 수정
vary: 값이 들어가는 필드
variants:
- 자기소개 문구
- 프로필 이미지 가져오기 주소
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 값이 들어가는 필드

값이 들어가는 필드만 변경한다. 두 변형은 같은 사건 그룹에 속한다. 실제 고객에게서 수집한 기록은 포함하지 않는다.

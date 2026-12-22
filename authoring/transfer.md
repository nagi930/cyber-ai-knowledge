---
id: demo-reading-004
type: 합성 비교 사례
status: draft
version: 0.4.0
updated: '2026-12-22'
topic: SSRF
group_id: demo-reading-004
synthetic: true
fixed:
  feature: 공동 독서 목록에 서지 정보 등록
  request_field: citation.link
  value: https://library.example/book
  context: 목록 편집 권한과 나머지 항목은 정상이다. 해당 주소가 검토 대상이다.
  policy: 서지에 외부 주소를 인용할 수 있다. 서버 작업에 읽어 올 자료의 주소를 넘길 때는 제휴 기관의 주소만 지정할 수 있다. 예외는 없다.
  approved_hosts: [partner.example]
  outbound_record: null
variant_field: processing
vary: 사건 당시 서지 정보를 저장한 뒤 실행하는 작업
variants:
- 저장 뒤 별도 작업이 이 주소를 받아 원격 자료에서 표지 이미지를 읽도록 예약한다.
- 서지에는 주소를 표시하되 표지는 기존 내부 식별자로 찾는다. 제출된 주소로 추가 작업을 예약하지 않는다.
---

# 다른 기능에 같은 원리를 적용하는 실습

두 상황 모두 서지 정보를 저장하고 표지를 표시한다. 검토할 입력은 `citation.link`다. 이 자료는 작성자가 문제를 검토하기 위한 공개 합성 예시로만 사용한다. `examples/pairs`와 모델 검색 색인에 포함하지 않는다. 프로필 사례와의 유사성 때문에 두 사례를 학습과 독립 평가 양쪽에 나눠 쓰지 않는다.

---
id: SSRF-EXCEPT
level: L3
type: 반례
topic: SSRF
origin: proposed
basis:
- SSRF-DECIDE
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 오판하기 쉬운 경우

같은 URL이 소개 문구와 이미지 가져오기 필드에 등장할 수 있다. 후자도 승인된 이미지 수집이라면 정상일 수 있다. URL 존재나 메타데이터 탐지명만으로 서버 접속을 확정할 수 없다.

## 근거와 출처

- [SSRF-DECIDE / 서버 측 요청 위조 / 요청을 구분하는 근거](SSRF-DECIDE.md)

---
id: SSRF-SELECT
level: L4
type: 학습 사례 선정
topic: SSRF
origin: proposed
task: select
basis:
- SSRF-DECIDE
- SSRF-EXCEPT
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 학습 사례 선정

한 주소를 유지하고 필드의 역할만 바꾼 합성 쌍으로 서버 동작을 판단하는 데 필요한 증거를 고르게 한다. 허용 정책이 주어지지 않으면 정책 위반의 확정 답안으로 쓰지 않는다.

## 근거와 출처

- [SSRF-DECIDE / 서버 측 요청 위조 / 요청을 구분하는 근거](../../L3/SSRF-DECIDE.md)
- [SSRF-EXCEPT / 서버 측 요청 위조 / 오판하기 쉬운 경우](../../L3/SSRF-EXCEPT.md)

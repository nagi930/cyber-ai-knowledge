---
id: SSRF-EVALUATE
level: L4
type: 평가 기준
topic: SSRF
origin: proposed
task: evaluate
basis:
- SSRF-DECIDE
- SSRF-EXCEPT
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 평가 기준

URL을 단순 저장하는 경우와 서버에서 가져오는 경우를 구별했는지 확인한다. 증거 없이 외부 연결이나 정보 유출을 단정했거나 EC2 관련 규칙을 Exchange CVE와 동일시했다면 수정을 요청한다.

## 근거와 출처

- [SSRF-DECIDE / 서버 측 요청 위조 / 요청을 구분하는 근거](../../L3/SSRF-DECIDE.md)
- [SSRF-EXCEPT / 서버 측 요청 위조 / 오판하기 쉬운 경우](../../L3/SSRF-EXCEPT.md)

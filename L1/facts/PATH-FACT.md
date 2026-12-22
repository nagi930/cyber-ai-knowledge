---
id: PATH-FACT
level: L1
type: 영향 범위
topic: PATH
origin: public_summary
basis: []
source_ids:
- CWE-22
- OWASP-PATH
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 파일 접근 범위를 판단하는 기준

제한 디렉터리 내부 파일을 가리켜야 하는 입력이라도 최종 경로가 제한 범위를 벗어날 수 있다. 디렉터리 접근 범위와 서버의 경로 해석 방식을 같이 확인한다.

## 근거와 출처

- [CWE-22 / CWE-22 / 5.1](../../sources/CWE-22.md)
- [OWASP-PATH / Path Traversal](../../sources/OWASP-PATH.md)

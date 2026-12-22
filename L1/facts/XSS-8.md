---
id: XSS-8
level: L1
type: 영향 범위
topic: XSS
origin: public_summary
basis: []
source_ids:
- CWE-79
status: draft
version: 0.4.0
updated: '2026-12-22'
---

# 입력과 웹 페이지 출력의 경계

CWE-79의 `Description`에서 설명하는 문제는 외부에서 제어하는 값이 웹 페이지 출력에 포함될 때 그 값에 필요한 처리가 제대로 이뤄지지 않는 경우다.

요청에서 입력값을 확인해도 브라우저가 받은 출력 위치와 표현 방식은 남은 질문이다. 이 요청에 대응하는 응답과 렌더링 문맥이 있어야 어느 위치에 어떤 형태로 반영됐는지 확인할 수 있다.

## 근거와 출처

- [CWE-79 / CWE-79 / 5.1](../../sources/CWE-79.md)

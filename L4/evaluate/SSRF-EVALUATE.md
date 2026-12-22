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
version: 0.4.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 평가 기준

요청의 주소, 필드 역할, 제출 제한과 실제 송신을 따로 검토한다. 답변에 인용한 값이 원문에 있어도 그 값이 왜 작업의 대상이 되는지 빠졌다면 근거를 보완하도록 한다.

`SSRF-DECIDE`와 `SSRF-EXCEPT`를 따라 정책과 주소가 같은 두 상황을 비교한다. 글로만 보관하는 설계와 서버가 자원을 가져오는 설계에서 서로 다른 결론이 가능한 이유를 설명해야 한다. 정상 용도를 배제하는 자료가 무엇인지, 적용 명세를 빼면 어떤 설명이 다시 가능해지는지도 본다.

판정이 맞아도 정책 문구만 되풀이한 답은 처리 근거를 수정한다. 송신 자료 없이 접속이나 유출을 확정하면 해당 주장을 철회하도록 한다. 두 자료가 충돌할 때는 어느 배포에 적용됐는지 확인할 단서를 제안한 답을 인정한다.

## 근거와 출처

- [SSRF-DECIDE / 서버 측 요청 위조 / 요청을 구분하는 근거](../../L3/SSRF-DECIDE.md)
- [SSRF-EXCEPT / 서버 측 요청 위조 / 오판하기 쉬운 경우](../../L3/SSRF-EXCEPT.md)

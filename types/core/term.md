---
id: TYPE-TERM
type: type-definition
status: reviewed
version: 0.12.0
updated: '2026-12-23'
key: term
scopes:
- shared
fields:
  term: string
  definition: string
  aliases: list
unique_by:
- domain
- term
---

# 용어

무엇을 가리키는지 한 문장으로 정의한다. 혼동하기 쉬운 개념을 대조하고 둘을 구분할 근거를 적는다. 동의어가 없으면 `aliases: []`로 둔다. 계산식은 지표 문서에 둔다.

[유형 사전과 필드 규칙](../README.md) / [작성 지침](../../AUTHORING.md)

---
id: TYPE-METRIC
type: type-definition
status: reviewed
version: 0.12.0
updated: '2026-12-23'
key: metric
scopes:
- shared
fields:
  unit: string
  time_field: string
  formula: string
  uses: strings
unique_by: []
---

# 지표

무엇을 한 건으로 세는지, 기준 시각, 포함과 제외 조건, 중복과 결측 처리를 적는다. `uses`에 사용한 데이터셋을 연결한다. 계산 예외와 반례를 독립된 합성 입력으로 시험한다.

[유형 사전과 필드 규칙](../README.md) / [작성 지침](../../AUTHORING.md)

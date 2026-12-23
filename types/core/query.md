---
id: TYPE-QUERY
type: type-definition
status: reviewed
version: 0.12.0
updated: '2026-12-23'
key: query
scopes:
- shared
fields:
  engine: string
  parameters: list
  outputs: strings
  implements: strings
  uses: strings
unique_by: []
---

# 조회문

구현하는 지표를 `implements`에, 입력 데이터셋을 `uses`에 적는다. 엔진, 바인딩 변수, 반환 열과 실행 전제 조건을 기술한다. SQL 코드 블록은 하나만 둔다. 조회 내용을 읽는 권한과 실행 권한을 구별한다.

[유형 사전과 필드 규칙](../README.md) / [작성 지침](../../AUTHORING.md)

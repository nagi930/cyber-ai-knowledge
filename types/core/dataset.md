---
id: TYPE-DATASET
type: type-definition
status: reviewed
version: 0.12.0
updated: '2026-12-23'
key: dataset
scopes:
- shared
fields:
  table: string
  grain: string
  keys: strings
  columns: strings
unique_by:
- domain
- table
---

# 데이터셋

테이블 이름, 한 행의 의미, 유일 키와 열을 선언한다. 열마다 값의 출처와 누락의 뜻을 설명한다. 다른 테이블과 연결할 때 행 수가 어떻게 달라지는지와 적재 범위를 검토한다.

[유형 사전과 필드 규칙](../README.md) / [작성 지침](../../AUTHORING.md)

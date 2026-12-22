---
id: TYPE-WAF-SIGNATURE
type: type-definition
status: draft
version: 0.11.0
updated: '2026-12-22'
key: waf-signature
scopes:
- hierarchy
fields:
  waf_vendor: string
  group: string
  signature: string
  field: string
  cves: list
unique_by:
- waf_vendor
- group
- signature
domain: cybersecurity
levels:
- L1
---

# WAF 제품 규칙

벤더, 제품군 또는 규칙 집합, 전체 식별자와 검사 대상을 원문에서 대조한다. 숫자 ID도 문자열이다. 개별 규칙의 직접 근거가 없으면 `cves: []`로 둔다. 보고서 번호나 부분 ID는 `knowledge`에서 범위를 밝혀 다룬다.

[유형 사전과 필드 규칙](../README.md) / [작성 지침](../../AUTHORING.md)

---
id: GUIDE-TYPES
type: guide
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# 지식 유형 사전

유형은 문서를 등록할 때 **어떤 값이 반드시 있어야 하고 어떤 검사를 통과해야 하는지** 정한다. 먼저 [계층별 작성법](../AUTHORING.md)에서 판단에 필요한 지식을 고르고, 아래에서 원본의 구조를 선택한다. 업무나 제품이 달라질 때는 `task`나 `waf_vendor`를 사용한다.

## 제공 유형

| 유형 | 적용 위치 | 검증할 내용 |
| --- | --- | --- |
| [knowledge](core/knowledge.md) | L1~L4 | 계층에 맞는 출처나 판단 근거가 있는지 확인한다. |
| [term](core/term.md) | shared | 정의한 용어와 동의어가 구분되는지 확인한다. |
| [dataset](core/dataset.md) | shared | 한 행의 의미가 명확하고 유일 키가 열 목록에 있는지 확인한다. |
| [metric](core/metric.md) | shared | 단위와 계산식이 있고 시간 열이 연결된 데이터셋에 있는지 확인한다. |
| [query](core/query.md) | shared | 지표와 데이터셋이 연결되고 SQL 블록과 입력 및 결과 명세가 있는지 확인한다. |
| [waf-signature](cybersecurity/waf-signature.md) | 보안 L1 | 벤더, 제품군과 전체 번호로 규칙을 구분한다. 동일한 제품군 안에서의 중복 등록을 막는다. |
| [vulnerability-advisory](cybersecurity/vulnerability-advisory.md) | 보안 L1 | 취약점 번호 형식, 고유성, 대상 제품과 원출처를 점검한다. |

업무별 첫 프롬프트, 원문 출처, 작성 지침, 유형 정의와 합성 사례에는 해당 파일의 형식이 있다. 이들은 위 표의 검색 대상 지식과 분리해 관리한다.

## 새 유형의 등록 판단

가령 ‘모니터랩 분석 절차’는 관제 절차와 제품 단서를 조합하면 찾을 수 있다. `type: knowledge`에 업무와 벤더를 지정한다. 반대로 WAF 규칙 번호는 제품군에 따라 의미가 달라질 수 있어 독립적인 고유 키가 필요하다. 이런 경우에만 유형 사전에 별도 항목을 추가한다.

1. 다른 유형과 달리 필요한 필드, 값의 범위, 중복을 가를 키를 적는다. 기존 유형과 조건이 같으면 태그로 충분한지 확인한다.
2. `types/<domain>/<key>.md`에 YAML과 작성법을 함께 둔다. 키는 도메인을 포함해 저장소 전체에서 고유한 영문 소문자 이름으로 짓는다. 공통 다섯 유형은 `core/`에 둔다.
3. `scopes`에는 `hierarchy` 또는 `shared`를 넣는다. `hierarchy`는 L1~L4에 속한다는 표시다. 계층이 제한될 때만 `levels`를 선언한다.
4. `fields`는 반드시 존재해야 하는 필드와 자료형의 짝이다. `string`은 비어 있지 않은 문자열, `strings`는 한 개 이상의 고유 문자열 목록이다. `list`는 빈 목록도 허용한다. `integer`와 `boolean`도 지원한다. 선택 항목과 의미상의 예외는 본문에서 설명한다.
5. `unique_by`에는 고유 키로 쓸 단일 값 필드들을 나열한다. 고유 키가 없으면 `[]`로 둔다. 문서 ID는 모든 유형에서 고유해야 한다.

### 사용자 지정 유형의 예

아래는 자산 분류 코드를 관리하기 위한 정의 예시다. 새 지식이 요구하는 범위를 먼저 정한 뒤 등록한다. 이 예시는 운영 유형으로 등록되어 있지 않다.

```markdown
---
id: TYPE-ASSET-CLASS
type: type-definition
key: asset-class
domain: cybersecurity
scopes: [shared]
fields:
  code: string
  description: string
unique_by: [domain, code]
status: draft
version: 0.1.0
updated: '2026-12-22'
---

# 자산 분류 코드

코드가 포괄하는 대상과 제외할 대상을 적는다. 같은 도메인에서 같은 코드를 중복 등록하지 않는다.
```

규칙을 등록하면 빌더와 검색기가 구조를 검사한다. 외부 시스템에 질의하거나 명령을 실행하는 기능은 추가되지 않는다. 전용 파서나 업무별 도구가 필요하면 구현과 테스트를 별도로 검토한다. [검증 방법](../README.md#새-지식-추가와-검증)을 따른다.

---
id: GUIDE-TYPES
type: guide
status: reviewed
version: 0.13.0
updated: '2026-12-23'
---

# 지식 유형과 필수 필드

**같은 방식으로 확인할 수 있는 문서는 같은 유형으로 관리한다.** 도메인과 업무가 다르더라도 필수값과 검증 방법이 같으면 기존 유형을 쓴다. 계층은 문서가 하는 일, 유형은 확인할 필드를 정한다.

| 유형 | 관리할 내용 | 원본 예시 |
| --- | --- | --- |
| [knowledge](core/knowledge.md) | L1~L4의 사실, 원리, 기준과 절차 | [중복 판단](../knowledge-management/L3/duplication/지식%20중복%20판단%20기준.md) |
| [term](core/term.md) | 정의와 동의어 | [주장과 근거](../knowledge-management/shared/term/주장과%20근거의%20차이.md) |
| [dataset](core/dataset.md) | 데이터 마트의 한 행과 키, 열 | [검토 이력](../knowledge-management/shared/dataset/지식%20변경안%20검토%20이력.md) |
| [metric](core/metric.md) | 한 건을 세는 단위와 포함 조건 | [채택 제안 건수](../knowledge-management/shared/metric/채택%20제안을%20받은%20변경안%20수.md) |
| [query](core/query.md) | 계산을 재현하는 조회문 | [합성 자료용 SQL](../knowledge-management/shared/query/채택%20제안%20변경안%20수%20집계.md) |

용어와 지표가 같은 계산을 같은 의미로 읽게 해 주는 시맨틱 레이어 역할을 한다. 사용한 입력은 `uses`, 관련 정의는 `references`, 구현한 지표는 `implements`, 가공 전 원천은 `derived_from`으로 연결한다. 이 자료는 해당 도메인의 `shared/`에서 찾는다.

## 사용자 지정 유형

새 유형은 고유한 필드나 중복 기준이 필요할 때 만든다. 예를 들어 가상의 출판 업무에서 판본마다 고유한 판본 번호가 필요하다면 `types/publishing/edition.md`에 아래처럼 등록할 수 있다.

```markdown
---
id: TYPE-EDITION
type: type-definition
key: edition
domain: publishing
scopes: [hierarchy]
levels: [L1]
fields: {edition_code: string, language: string}
unique_by: [domain, edition_code]
status: reviewed
version: 0.1.0
updated: '2026-12-23'
---

# 판본

같은 작품의 판본마다 발행처가 정한 번호와 언어를 기록한다.
```

예시를 사용할 때는 별도 검토 후 등록한다. `key`는 저장소 전체에서 고유하게 정한다. `scopes`에는 `hierarchy` 또는 `shared`를 적는다. 제한할 계층이 있을 때만 `levels`를 쓴다. 필드 형식은 `string`, `integer`, `boolean`, `list`, `strings`다. 두 목록 형식은 중복 없는 문자열을 받고 `strings`는 한 항목 이상 필요하다. `unique_by`에는 단일 값 필드를 쓰고 추가 고유 키가 없으면 빈 배열을 쓴다.

유형을 등록해도 도구 실행 권한은 늘어나지 않는다. 새 도메인의 원본은 [작성 지침](../AUTHORING.md)의 공통 필드를 함께 갖춘다.

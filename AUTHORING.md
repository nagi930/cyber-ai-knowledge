---
id: AUTHORING
type: guide
status: reviewed
version: 0.13.0
updated: '2026-12-23'
---

# 지식 한 건을 등록하고 고치는 방법

**읽은 사람이 무엇을 확인하거나 결정할 수 있어야 하는지 먼저 한 문장으로 적는다.** 그 문장에 두 가지 독립적인 결정이 있다면 서로 다른 근거를 쓰는지 살펴본다. 원본을 나누는 기준은 분량보다 따로 바뀌거나 인용될 가능성이다.

[작성 프롬프트](authoring/prompt.md) / [이름과 폴더](authoring/naming.md) / [독립 검토](authoring/review.md) / [작업 예시](examples/walkthrough.md)

## 1. 새로 쓸 범위 결정

1. [전체 색인](INDEX.md)과 `search_knowledge`에서 제목, 동의어, ID와 대표 문구를 찾는다. 검색어 하나에 결과가 없으면 원자료와 관련 문서도 본다.
2. 새 문장을 [비교 단위](knowledge-management/L1/duplication/지식%20비교를%20위한%20주장%20구성%20요소.md)로 나눈다. 같은 조건을 설명하는 원문을 모으고 독립적인 출처인지 확인한다.
3. 겹치는 부분은 기존 문서에 남긴다. 같은 질문의 예외는 보완한다. 독립된 질문은 따로 쓴다. 값이 충돌하면 적용 조건과 시점을 대조한다.
4. 기존 ID를 사용하는 곳을 확인한다. 파일을 합치거나 나누면 새 목적지와 기존 인용의 의미를 함께 검토한다.

## 2. 저장 위치 결정

한 분야의 원본은 `<도메인>/` 안에 둔다. 계층마다 같은 주제 폴더를 만들어도 좋지만, 필요 없는 계층이나 업무를 미리 채우지 않는다. 한 분야 안에서 다른 주제의 근거를 직접 연결할 수 있다.

| 쓰려는 내용 | 위치 | 본문에 포함할 핵심 |
| --- | --- | --- |
| 원문으로 확인한 사실 | `L1/<주제>/` | 원자료 위치, 확인할 수 있는 범위와 예외 |
| 조건에 따른 변화 | `L2/<주제>/` | 입력과 처리의 관계, 같은 입력에서 결과가 달라지는 조건 |
| 결론을 내리는 기준 | `L3/<주제>/` | 필요한 증거, 판단 조건, 반례와 보류 해제 조건 |
| 에이전트가 수행할 업무 | `L4/<업무>/` | 첫 지시문, 허용 도구, 실행 스크립트, 중단 조건, 출력 |
| 용어, 테이블, 지표, SQL | `shared/<유형>/` | [유형 사전](types/README.md)의 필수 필드와 해석 범위 |
| 발행 자료와 규약 | `sources/` | 원문, 발행 주체, 적용 범위와 직접 확인한 위치 |

### 원본 한 건의 형식

아래는 [실제 원본](knowledge-management/L1/identification/문서%20ID와%20파일%20경로.md)을 바탕으로 간추린 초안이다. 연습용 ID를 그대로 등록하지 않는다.

```markdown
---
id: KM-EXAMPLE
type: knowledge
domain: knowledge-management
level: L1
topic: identification
origin: project
source_ids: [SRC-RECORD]
aliases: [파일 이동]
status: draft
version: 0.1.0
updated: '2026-12-23'
---

# 파일을 옮길 때 유지할 문서 ID

기존 주장이 같다면 문서를 옮겨도 ID를 유지한다. 원본의 위치를 가리키는 상대 링크는 새 경로에 맞춘다. 문서 규약의 ‘문서의 식별’ 항목에 근거한다.
```

## 3. 근거와 결정을 연결하는 방법

| 필드 | 작성 규칙 |
| --- | --- |
| `id` | 대문자로 시작하고 영문 대문자, 숫자, 하이픈과 밑줄로 작성한다. 저장소 전체에서 한 번만 쓴다. |
| `origin` | 프로젝트 규약은 `project`, 공개 자료 요약은 `public_summary`, 자료를 종합한 설명은 `synthesis`, 판단이나 절차 제안은 `proposed`로 적는다. 합성 사례는 실습 폴더에서 관리한다. |
| `source_ids` | 직접 근거로 쓴 원자료의 ID다. L1은 필수다. 공개 자료에는 `origin: public`인 출처를 만들고 발행처 `publisher`, `url`, 확인 위치 `locator`, 확인일 `checked_on`을 적는다. |
| `basis` | 근거가 되는 같은 도메인의 지식 ID다. L2와 L3에는 직접 출처 또는 근거가 필요하다. 순환 인용은 허용하지 않는다. |
| `claims` | 반복 비교할 주장만 구조화한다. `subject`, `property`, `scope`, `value`는 문자열이고 `source_ids`에는 그 주장을 직접 확인한 근거만 적는다. [실제 예](knowledge-management/L1/identification/문서%20ID와%20파일%20경로.md)를 참고한다. |
| `aliases`, `tags` | 사람이 쓰는 다른 말과 추가 분류다. 새 이름이나 주제를 새 유형으로 만들지 않는다. |
| `legacy_paths` | 파일을 옮겼다면 루트부터 시작하는 이전 경로를 목록에 추가한다. 공백을 그대로 쓰고 본문의 링크는 새 경로로 고친다. |
| `status`, `version`, `updated` | 초안 `draft`, 검토 완료 `reviewed`, 대체된 이력 `retired`를 구분한다. 변경 시 세 자리 버전과 날짜를 갱신한다. 대체 이력에는 `replaced_by`로 후속 ID 목록을 남긴다. |

### L3를 만드는 시점

기존 결정을 찾고 같은 증거에서 같은 결론과 보류 조건이 나오는지 확인한다. 맞으면 기존 `decision`을 사용한다. 일부가 다르면 그 차이가 기존 기준에도 적용되는지 살펴본다. 서로 다른 결정을 내릴 때만 새 키를 제안한다.

- L3의 `decision`은 판단의 고유 키, `inputs`는 판단할 때 필요한 입력 목록이다. 본문에 ‘판단 기준’, ‘반례’, ‘보류와 재검토’ 세 절을 둔다.
- `rule_kind`는 근거 기반 `evidence`, 경험 기반 `experience`, 정책 기반 `policy`로 나눈다. 경험 기준은 성립하지 않았던 조건과 검증한 사례 범위를 기록한다.
- 정책 기준을 검토 완료로 전환할 때는 `authority`에 승인된 출처 ID를 넣고 `source_ids`에도 포함한다. 해당 출처는 `origin: policy`와 책임 주체 `owner`, 적용일 `effective`, 확인 위치 `locator`를 갖춰야 한다. 실제 승인 여부는 검토자가 원문에서 확인한다.

### L4를 만드는 시점

업무를 정의할 때 `task`와 `topic`은 업무 폴더명에 맞춘다. `decisions`에는 필요한 L3의 결정 키를 적는다. L3의 문서 ID를 `basis`에 다시 쓰지 않는다. 직접 읽을 사실과 원리는 `basis`에, 공통 자료는 `uses`나 `references`에 연결한다. 판단이 필요 없는 조회라면 `decisions: []`를 사용할 수 있다.

`tools`에는 실제 제공되는 함수만 넣고 본문에서 각 도구를 언제 쓰는지 설명한다. 업무를 수행하기 전 `assess_task`로 부족한 기준을 확인한다. 문서를 저장할 수 있어도 기준이 준비될 때까지 업무를 실행하지 않을 수 있다.

지침의 `runner: scripts/run.py`는 해당 업무의 실행 파일을 가리킨다. [검토 업무의 예](knowledge-management/L4/knowledge-review/scripts/run.py)처럼 업무 ID와 대표 명령을 연결한다. 공통 도구는 [공통 코드](runner.py)에서 호출하고, 해당 업무만의 처리가 필요할 때만 같은 폴더의 `scripts/`에 추가한다. 입력 형식과 허용 범위를 검토하고 [실행 예시](authoring/tools.md)를 함께 갱신한다.

## 4. 검증하고 변경안 제출

[검토 지침](authoring/review.md)으로 기존 입력과 반례를 대조한다. 초안에서 검토 완료로 전환할 때는 사람이 변경 내용과 근거를 확인한다. 기존의 사용 중인 지식을 바꾸려면 별도 브랜치에서 초안과 기존 버전을 비교한다. 검토 전 변경안이 실행용 색인에 들어가지 않게 한다.

```bash
python3 build.py
python3 build.py --check
python3 knowledge.py check
python3 -m unittest discover -s tests
```

[전체 색인](INDEX.md)에서 링크와 제목을, [도구 안내](authoring/tools.md)에서 검색과 업무 준비 상태를 확인한다. 변경 이유, 인용에 미치는 영향과 확인하지 못한 부분을 검토자에게 전달한다.

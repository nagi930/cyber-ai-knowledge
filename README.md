---
id: README
type: guide
status: reviewed
version: 0.13.0
updated: '2026-12-23'
---

# 지식관리 에이전트

**기존 설명을 살리고 달라진 부분만 고칩니다.** 이 저장소는 새 자료를 읽고 기존 지식과 대조해 검토할 변경안을 만드는 방법을 담고 있습니다. 같은 판단 기준을 문서 등록과 개정에서 다시 쓸 수 있습니다.

[사례로 시작하기](examples/walkthrough.md)　/　[지식관리 도메인](knowledge-management/README.md)　/　[전체 계층 색인](INDEX.md)　/　[지식 작성법](AUTHORING.md)

## 대출 안내 한 문장을 추가하는 과정

기존 안내에 “일반 회원은 책을 14일 동안 빌릴 수 있다”라고 적혀 있습니다. 새 공지에는 “일반 회원은 14일 동안 빌리고 한 번 연장할 수 있다”라고 적혀 있습니다. 같은 대상과 같은 적용 기간이라는 가정 아래 다음과 같이 처리합니다.

| 확인한 내용 | 처리 | 판단 근거 |
| --- | --- | --- |
| 대출 기간 14일 | 기존 문서를 유지합니다. | 이미 같은 질문에 같은 답을 제공합니다. |
| 연장 1회 | 새 조건만 보완할지 독립 문서로 둘지 검토합니다. | 연장 자격이 따로 바뀌거나 인용되면 분리할 이유가 있습니다. |
| 모든 회원의 연장 가능 여부 | 보류합니다. | 공지에서 확인한 범위는 일반 회원입니다. |

이 예시는 합성 자료입니다. 실제 규정이나 에이전트가 임의로 정할 정책으로 사용하지 않습니다.

## 하려는 일에서 시작하기

| 업무 | 먼저 읽을 L4 지침 | 결과 |
| --- | --- | --- |
| 자료 추가 | [기존 지식과 대조한 뒤 등록하기](knowledge-management/L4/knowledge-registration/신규%20지식%20등록.md) | 재사용할 부분과 새로 추가할 주장 |
| 기존 문서 개정 | [변경된 조건과 기존 인용 검토하기](knowledge-management/L4/knowledge-revision/기존%20지식%20개정.md) | 수정 전후 문장, 영향받는 업무, 분리 또는 통합안 |
| 독립적인 검토 | [변경안의 근거와 반례 검토하기](knowledge-management/L4/knowledge-review/지식%20변경안%20검토.md) | 채택 제안, 수정 요청, 보류 또는 중복 종료 |
| 새 업무 설계 | [판단 기준과 근거 설계하기](knowledge-management/L4/task-design/신규%20업무%20설계.md) | 재사용할 기준, 부족한 근거와 새 기준 초안 |

각 업무 폴더에는 **첫 지시문을 담은 Markdown 파일과 `scripts/run.py`**가 있습니다. [등록](knowledge-management/L4/knowledge-registration/scripts/run.py), [개정](knowledge-management/L4/knowledge-revision/scripts/run.py), [검토](knowledge-management/L4/knowledge-review/scripts/run.py), [설계](knowledge-management/L4/task-design/scripts/run.py) 스크립트는 각 지침이 허용한 도구만 호출합니다. [업무별 실행 예시](authoring/tools.md)에서 같은 입력을 직접 조회하거나 미리 받아 보는 방법을 설명합니다.

## 폴더를 찾는 순서

첫 폴더에서 업무 분야를 고릅니다. 지금은 [knowledge-management](knowledge-management/) 한 분야를 제공합니다. 그 아래에 원본, 판단 기준, 업무 지침과 자료를 함께 둡니다. 분야를 가로질러 같은 계층을 비교할 때는 [전체 색인](INDEX.md)을 엽니다.

| 위치 | 무엇을 담는지 | 예시 |
| --- | --- | --- |
| [L1](knowledge-management/L1) | 직접 확인할 수 있는 사실과 명세 | [두 주장을 비교할 때 기록할 항목](knowledge-management/L1/duplication/지식%20비교를%20위한%20주장%20구성%20요소.md) |
| [L2](knowledge-management/L2) | 조건에 따라 결과가 달라지는 원리 | [문장이 비슷해도 수정 범위가 달라지는 이유](knowledge-management/L2/duplication/지식의%20부분%20중복이%20발생하는%20원리.md) |
| [L3](knowledge-management/L3) | 결론을 내릴 조건, 반례와 보류 조건 | [중복 판단 기준](knowledge-management/L3/duplication/지식%20중복%20판단%20기준.md) |
| [L4](knowledge-management/L4) | 업무별 첫 지시문과 사용할 도구 | [등록 절차](knowledge-management/L4/knowledge-registration) |
| [shared](knowledge-management/shared) | 같은 의미로 쓰는 용어와 계산 | [채택 제안을 받은 변경안 수](knowledge-management/shared/metric/채택%20제안을%20받은%20변경안%20수.md) |
| [sources](knowledge-management/sources) | 원자료와 그 자료가 설명하는 범위 | [문서와 연결 규약](knowledge-management/sources/문서와%20연결%20규약.md) |

**계층은 지식의 역할을, 유형은 문서에 필요한 필드를 정합니다.** [유형 사전](types/README.md)에는 일반 지식, 용어, 데이터셋, 지표, 조회문이 있습니다. 원본 한 건을 YAML 프론트매터가 있는 Markdown 한 파일에 두고, 인용은 바뀌지 않는 ID로 연결합니다.

[이름과 폴더를 정하는 방법](authoring/naming.md)에 따라 영문 폴더명은 `task-design`처럼 쓰고 한글 파일명은 [문서 ID와 파일 경로.md](knowledge-management/L1/identification/문서%20ID와%20파일%20경로.md)처럼 띄어 씁니다. `문서ID`와 옛 파일명 `문서-id와-파일-경로.md`로 검색해도 `KM-ID`가 나옵니다.

## 업무에 필요한 만큼 연결하기

등록과 개정은 같은 기준을 사용하고, 개정할 때는 기존 문서에 미칠 영향도 확인합니다. 아래는 전체 연결 중 일부입니다.

```mermaid
flowchart TD
    A["L4 자료 등록"] --> C["L3 중복 범위 판단"]
    B["L4 기존 지식 개정"] --> C
    B --> D["L3 재검토 범위 판단"]
    C --> E["L2 부분 중복이 생기는 이유"]
    D --> F["L2 변경이 전달되는 과정"]
    E --> G["L1 주장의 조건"]
    F --> H["L1 문서 연결 필드"]
    G --> I["원자료와 규약"]
    H --> I
```

L1을 먼저 등록하고 필요해지면 L2를 보완할 수 있습니다. 사실만 조회하는 업무는 L1을 직접 읽습니다. 판단이 필요하면 L4의 `decisions`가 같은 분야의 검토된 L3를 찾습니다. 필요한 결정 하나라도 빠지면 그 업무의 자동 시작을 보류합니다. 확인한 사실은 별도로 조회할 수 있습니다.

## 로컬에서 실행하기

Python 3.10 이상을 사용합니다. 이미 생성된 색인의 검색에는 표준 라이브러리만 필요합니다. 편집, 초안 비교와 실습에는 PyYAML이 필요합니다.

```bash
python3 -m pip install -r requirements-dev.txt
python3 practice.py
python3 knowledge-management/L4/knowledge-review/scripts/run.py call search_knowledge '{"query":"문서ID"}'
python3 knowledge.py call search_knowledge '{"query":"부분 중복"}'
python3 knowledge.py call impact '{"id":"KM-CLAIM"}'
python3 knowledge.py call assess_task '{"decisions":["match-claim","approve-fee"]}'
```

마지막 예에서 `match-claim`은 기존 기준을 찾고, 가상의 `approve-fee`는 비어 있는 결정으로 표시됩니다. [도구 연동 안내](authoring/tools.md)에서 직접 탐색과 사전 조회 예시를 확인할 수 있습니다.

이 저장소는 첫 프롬프트, 조회와 비교 도구, 초안 검사 코드를 제공합니다. 자연어 해석과 본문 작성에는 사용하는 AI 에이전트의 모델을 연결합니다. 실습은 네트워크나 모델 호출 없이 재현됩니다. 도구는 원본 수정이나 GitHub 발행을 수행하지 않습니다.

## 새 지식 추가와 검증

[작성 지침](AUTHORING.md)과 [작성 프롬프트](authoring/prompt.md)를 보고 원본을 수정합니다. 생성된 `catalog.json`, `tools.json`과 색인은 직접 편집하지 않습니다.

```bash
python3 build.py
python3 build.py --check
python3 knowledge.py check
python3 -m unittest discover -s tests
```

`build.py`는 파일명, 이전 경로 중복, 문서 연결, 내부 링크와 업무별 스크립트를 검사합니다. `knowledge.py check`는 해당 분야의 검토된 업무가 시작 가능한지 확인합니다. 문장의 의미와 정책 권한은 [검토 지침](authoring/review.md)에 따라 사람이 대조합니다.

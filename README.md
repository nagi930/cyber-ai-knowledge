---
id: README
type: guide
status: reviewed
version: 0.20.0
updated: '2026-12-23'
---

# 지식관리 에이전트

**지식관리는 어떤 주장을 어떤 조건에서 믿고 다시 쓸 수 있는지 근거와 함께 관리하는 일입니다.** 새 자료가 들어오면 기존 원본과 겹치는 부분, 달라진 조건, 판단을 보류할 부분을 구분합니다. 변경한 뒤에도 이전에 내린 판단의 근거를 찾을 수 있어야 합니다.

[합성 자료로 실습하기](examples/walkthrough.md)　/　[지식관리 도메인](knowledge-management/README.md)　/　[전체 계층 색인](INDEX.md)　/　[지식 작성법](AUTHORING.md)

## 한 문장과 여러 주장이 같은 뜻인 경우

**0.20.0부터 두 검토자가 주장을 다르게 나눠도 어떤 조건에서 같은 결론이 나오는지 비교합니다.** 가령 한 사람은 “본점 또는 지점에서 접수증을 재발행할 수 있다”라고 적고, 다른 사람은 본점과 지점의 규칙을 따로 적을 수 있습니다. 각 장소에서 같은 권한을 확인하고 해당 원문을 연결하면 두 해석은 일치합니다.

반대로 두 검사를 **모두** 통과해야 한다면 검사 하나만 통과해도 된다는 두 주장으로 나눌 수 없습니다. 한쪽에만 예외가 빠지거나 권한이 다를 때도 보류합니다.

[새 문항 18건](tests/semantic_review/README.md)에서 정상 자료를 보류한 건수는 12건 중 10건에서 1건으로 줄었습니다. 오류 자료 6건은 모두 보류했습니다. 처음 12건을 보며 코드를 보완했고, 그 뒤 따로 시험한 6건의 정답 수는 3건에서 5건으로 늘었습니다. 일부 문항은 두 검토자가 의도적으로 표현 방식을 달리하도록 구성했습니다.

[판단 기준](knowledge-management/L3/duplication/지식%20중복%20판단%20기준.md#문장-수가-다를-때-같은-뜻으로-보는-조건) / [검토 절차](knowledge-management/L4/knowledge-review/지식%20변경안%20검토.md#두-검토자가-주장을-다르게-나눈-경우) / [비교 결과 읽기](authoring/moduagent.md#서로-다른-수의-주장을-비교하는-방법)

## 본문에만 있는 조건과 예외 검토

“파일을 옮겨도 **같은 의미를 유지하면** ID를 보존한다.”에서 굵은 부분을 빼면 의미가 달라져도 이전 ID를 쓸 수 있다는 해석이 생깁니다. 결론만 대조하면 이 차이를 놓칩니다.

**0.19.0부터 지식 검토를 요청하면 첫 번째 분석 결과에 따라 다음 단계를 고릅니다.** 단순 기록은 인용을 확인하고 기존 자료와 비교합니다. 단위가 틀렸거나 필수 조건이 빠졌다면 바로 보완을 요청합니다. 오판의 영향이 크면 다른 검토자가 원문을 따로 읽고 결론이 갈리는 경우를 시험합니다.

세 가지 결과를 따로 읽어야 합니다. 원문을 그대로 옮겼어도 에이전트가 조건을 다르게 해석할 수 있습니다. 두 해석이 일치해도 시행 연도나 승인자 명단이 없으면 실제 업무에 적용하기 어렵습니다.

| 확인할 내용 | 결과에서 볼 곳 |
| --- | --- |
| 원자료와 본문이 일치하는지 | `fidelity`와 문제를 발견한 구절 |
| 두 해석이 합치하는지, 단일 검토라면 기본 검사를 통과했는지 | `interpretation`, `wording`과 `problems` |
| 업무에 필요한 정보가 빠졌는지 | `application`의 보완 사유와 필요한 정보 |
| 누가 어떤 이유로 검토했는지 | `route`의 검토 방식, 선택 사유와 `roles_run` |

`candidate`만 기존 주장과 비교합니다. `needs_review`이면 원문과 보류 사유를 다시 확인합니다. 두 결과 모두 업무 실행이나 발행을 승인하지 않습니다.

[독립 검토 선택 기준](knowledge-management/L3/quality/독립%20검토가%20필요한%20변경.md) / [검증 결과와 남은 한계](tests/review_policy/README.md) / [ModuAgent 실행 방법](authoring/moduagent.md#검토-방식-선택)

[ModuAgent로 실행하기](authoring/moduagent.md)에서 조건이 누락된 경우를 재현할 수 있습니다. 기존 실행 환경을 유지하려면 [본문과 출처를 가져오는 도구](authoring/tools.md#본문에서-주장을-찾는-절차)와 [두 해석을 대조하는 코드](claim_review.py)를 사용합니다.

## 변경안을 판단하는 흐름

새 자료가 들어오면 기존 주장을 찾고 원문이 뒷받침하는 범위를 비교합니다. 같은 표현이 검색되지 않으면 원자료에서 해당 표현을 찾고 그 자료를 인용한 문서로 이동할 수 있습니다. 같은 뜻이면 기존 ID를 유지합니다. 의무의 대상이나 내용이 넓어지면 넓어진 부분만 바로잡고, 원문 위치만 있으면 확인할 조항을 요청합니다.

| 확인할 내용 | 보완한 동작 |
| --- | --- |
| 한 문서에 여러 변경이 겹친 경우 | 같은 조건은 한 곳으로 모읍니다. 담당자가 다른 규칙은 별도로 남기고, 충돌하는 범위만 보류합니다. 이전 인용이 어느 문장으로 이어지는지도 확인합니다. |
| 두 표현의 의미 | 검색 별칭과 원문이 정의한 동의어를 구분합니다. `compare_claims`는 값의 표기 차이를 `check_value`로 돌려줍니다. 기존 `conflict`에 의존하는 호출자는 이 분기를 변경해야 합니다. |
| 실제 수정 필요성 | 원본과 뜻이 같고 수정할 문구가 없다면 초안을 만들지 않습니다. 근거가 바뀌면 직접 인용과 간접 인용을 나눠 확인합니다. |
| 지식의 준비 상태 | 같은 결정의 초안이 있으면 검토를 이어갑니다. 업무에 필요한 근거가 연결돼도 실행 권한과 실제 입력은 별도로 확인합니다. |
| 변경안 검사 | 구조, 본문과 주장 변경, 원문의 문자열 일치를 나눠 보여 줍니다. 근거가 주장을 뒷받침하는지는 원문과 대조합니다. |

[144회 본검증](tests/main_eval/README.md)에서는 교육, 제조, 분석 분야의 24개 요청을 두 방식으로 각각 세 번 실행했습니다. [문항별 실제 응답](tests/main_eval/answers.md)에서 어떤 조건이 결론을 바꿨는지 살펴보세요. [복합 개정 사례](tests/main_eval/answers.md#06-부분-중복-충돌과-문서-재구성)는 같은 문서 안에서도 통합할 내용과 따로 남길 내용을 어떻게 나누는지 보여 줍니다.

이전 [24회 재검증 결과와 이전 버전 비교](tests/evaluation/README.md)에서 도구 사용량을 비교하고 [문항별 답변](tests/evaluation/answers.md)에서 직접 조회와 사전 조회의 판단 근거를 읽을 수 있습니다. 합성 검증 자료는 지식 색인에 들어가지 않습니다.

## 변경 후에도 같은 근거를 찾는지 확인하기

**문서를 나누거나 합칠 때 무엇을 보존해야 하는지 변경 전 원본에서 찾습니다.** 0.17.0부터 등록, 개정, 검토 에이전트가 기존 사실과 출처, 인용한 절과 사용하는 업무를 함께 조회할 수 있습니다. 초안 단계에서 한 번, 실제 파일을 바꾼 뒤 독립된 검증 과정에서 한 번 더 확인합니다.

| 시점 | 확인할 내용 |
| --- | --- |
| 변경 전 | 원본의 대상, 조건, 값과 출처를 기록합니다. 같은 값을 여러 절에서 쓰면 어느 절의 사실인지 단정하지 않습니다. |
| 초안 작성 후 | 예전 링크가 가리키는 사실과 업무가 사용하는 사실이 같은지 대조합니다. 초안에 앞서 확인한 원본의 지문을 붙이면 중간에 바뀐 자료도 발견할 수 있습니다. |
| 파일 변경 후 | 검토자가 보관한 이전 기록을 기준으로 Markdown을 다시 읽습니다. 기존 인용과 작업에 필요한 근거를 잃지 않았는지 확인합니다. |

[변경 전 기록을 만들고 대조하는 방법](authoring/tools.md#변경-전-기록과-독립-검사) / [오류 8개와 예외 누락 시험](tests/preservation/README.md)

자동 비교가 다루는 범위는 기존 사실과 연결의 보존입니다. 새 정책의 타당성이나 업무 실행 권한은 별도로 검토합니다.

[공연장 물품 보관소 검증](tests/transfer/README.md)에서 반환증 확인과 재발급 접수처 안내를 분리했습니다. [이전 안내문](tests/transfer/sample/before.md)과 [AI가 작성한 초안](tests/transfer/sample/draft/cloakroom/L1/receipt/보관소%20이용%20안내.md)의 두 절을 비교할 수 있습니다. 자료는 모두 합성이며 지식관리 검색에는 포함되지 않습니다.

문서가 열려도 다른 규칙을 가리킬 수 있습니다. [참조 검사기](verify_references.py)는 미리 지정한 링크 목적지와 업무별 근거 경로, 유지할 주장을 확인합니다. 아래 명령은 이 저장소의 개정 업무가 구조 변경 기준을 거쳐 문서 ID 규칙까지 이어지는지 검사합니다.

```bash
python3 verify_references.py tests/transfer/management.json
```

0.16.1부터 영향 분석 권한이 없는 업무도 `id`를 지정해 사전 조회할 수 있습니다. [권한별 동작](authoring/tools.md#사전-조회에서-영향-분석-권한)을 확인하세요.

## 여러 분야에 적용하는 방법

공통으로 사용하는 것은 지식을 비교하고 변경하는 방법입니다. 대상의 뜻, 적용 범위, 판단 권한과 허용 조건은 **검토할 분야의 원자료**에서 확인합니다.

| 공통으로 판단할 일 | 각 분야에서 확인할 정보 |
| --- | --- |
| 두 주장이 같은 내용을 설명하는지 | 대상, 용어의 정의, 값의 단위와 적용 조건 |
| 겉으로 다른 두 주장이 실제로 충돌하는지 | 관찰 방법, 원문이 적용되는 범위, 권한과 정정 이력 |
| 기존 지식을 어디까지 고쳐야 하는지 | 따로 관리할 근거, 예외, 변경된 내용을 사용하는 곳 |
| 업무에 기존 기준을 쓸 수 있는지 | 필요한 입력, 같은 조건에서의 결론과 보류 사유 |

[일곱 가지 판단 기준](knowledge-management/README.md#자주-필요한-판단)은 특정 분야의 실습을 읽지 않아도 적용할 수 있습니다. [다른 분야의 원본을 검토하는 방법](authoring/tools.md#다른-분야의-지식-검토)에서 업무 지침과 검토 대상의 범위를 확인할 수 있습니다.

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

등록과 개정은 같은 기준을 사용합니다. 기존 지식의 의미가 바뀌면 ID를 그대로 유지해도 다른 문서에 미칠 영향을 확인합니다. 아래는 전체 연결 중 일부입니다.

```mermaid
flowchart TD
    A["L4 자료 등록"] --> C["L3 중복 범위 판단"]
    B["L4 기존 지식 개정"] --> C
    B --> D["L3 재검토 범위 판단"]
    A --> D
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
python3 knowledge.py call assess_task '{"decisions":["match-claim","confirm-archive"]}'
```

[간결한 조회](authoring/tools.md#간결한-조회와-전체-조회-선택)를 쓰려면 `--view compact`를 지정합니다. 업무의 첫 지시문을 다시 보내지 않고 공통 참고 자료의 일부를 발췌합니다. 다른 분야에서 검토하는 원본과 원자료는 그대로 제공합니다. 기본값은 전체 조회인 `full`입니다.

```bash
python3 knowledge.py --task revise --view compact prefetch '{"id":"KM-CLAIM","query":"중복"}'
```

위의 `assess_task` 예에서 `match-claim`은 기존 기준을 찾고, 가상의 `confirm-archive`는 비어 있는 결정으로 표시됩니다. [도구 연동 안내](authoring/tools.md)에서 직접 탐색과 사전 조회 예시를 확인할 수 있습니다.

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

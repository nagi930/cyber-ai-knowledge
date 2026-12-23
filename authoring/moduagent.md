---
id: GUIDE-MODUAGENT
type: guide
status: reviewed
version: 0.21.0
updated: '2026-12-23'
---

# ModuAgent로 지식관리 업무 실행하기

**ModuAgent를 선택형 런타임으로 사용한다.** 런타임은 모델에 지시문을 보내고 도구 호출을 처리하며 결과를 돌려준다. 업무에 필요한 지식과 허용 도구는 이 저장소가 정한다. 독립 검토에서 이견이 남으면 제안 작성을 시작하지 않는다. 어떤 결과도 지식 파일을 자동으로 수정하거나 발행하지 않는다.

검토한 소스는 [nagix999/moduagent 0.21.0](https://github.com/nagix999/moduagent/tree/d1d883de87795c2c207eca95334ce2ae810ff91c)이다. [패키지 설정](https://github.com/nagix999/moduagent/blob/d1d883de87795c2c207eca95334ce2ae810ff91c/pyproject.toml)에 개발 단계가 Alpha로 표시돼 있어 [선택 설치 파일](../requirements-moduagent.txt)에 확인한 커밋을 고정했다. 기본 검색, 사전 조회와 보존 검사는 그대로 실행할 수 있다.

## 역할과 권한

| 업무 | 실행 방식 | 판단을 맡는 곳 |
| --- | --- | --- |
| 등록, 개정, 검토, 설계 | [Agent.create](https://github.com/nagix999/moduagent/blob/d1d883de87795c2c207eca95334ce2ae810ff91c/moduagent/agent.py#L98)에 L4 본문을 첫 지시문으로 전달한다. | [Knowledge.start](../knowledge.py)가 업무 준비 상태와 허용 도구를 정한다. |
| 에이전트 직접 조회 | 허용한 도구만 [ToolSchema](https://github.com/nagix999/moduagent/blob/d1d883de87795c2c207eca95334ce2ae810ff91c/moduagent/tools/base.py#L40)로 등록한다. | [연결 코드](../modu_runtime.py)가 인수를 검사한다. 실제 요청은 `Knowledge.call`이 업무와 분야를 다시 확인한 뒤 처리한다. |
| 워커 사전 조회 | 워커가 먼저 조회한 자료를 메시지에 넣는다. 모델에 도구를 주지 않는다. | 호스트가 조회할 자료를 고른다. 모델은 부족한 자료를 도구로 추가 조회할 수 없다. |
| 독립 검토 | 추출과 검토를 도구 없는 별도 세션에서 실행한다. 각각 [응답 형식](https://github.com/nagix999/moduagent/blob/d1d883de87795c2c207eca95334ce2ae810ff91c/moduagent/output/codecs.py#L16)을 지정한다. | [대조 코드](../claim_review.py)가 원문 위치, 인용, 두 해석의 차이와 도중에 바뀐 자료를 검사한다. |
| 채택과 발행 | 초안과 미해결 쟁점까지만 전달한다. | 검토자가 적용 범위와 근거를 확인한다. 발행 권한은 실행 도구에 포함하지 않는다. |

## 조건 하나가 빠졌을 때의 결과

새 글에 “파일을 옮겨도 같은 의미를 유지하면 ID를 보존한다.”라고 적혀 있다. [저장소 규약의 문서 식별 조항](../knowledge-management/sources/문서와%20연결%20규약.md#문서의-식별)에서 같은 문장을 확인할 수 있다.

| 확인할 내용 | 첫 번째 해석 | 두 번째 해석 |
| --- | --- | --- |
| 결론 | ID를 보존한다 | ID를 보존한다 |
| 적용 범위 | 파일을 옮겨도 의미가 같은 경우 | 파일을 옮기는 모든 경우 |
| 의미까지 달라졌을 때 | 해당 조항만으로 결정할 수 없다 | 여전히 이전 ID를 쓰게 된다 |

두 번째 해석을 따르면 의미가 달라져도 예전 인용이 계속 같은 사실을 가리킨다고 오해할 수 있다. 아래 두 번째 시험에서 `problems`의 `scope`와 `condition`으로 차이를 확인한다. 재검토할 때는 원문의 조건을 복원하고 의미가 달라졌다면 새 ID가 필요한지 따로 판단한다.

```bash
python3 -m pip install -r requirements-moduagent.txt
python3 examples/claim_check.py
python3 examples/claim_check.py --omit-condition
python3 -m unittest discover -s tests -p 'test_modu_runtime.py'
```

[실행 예제](../examples/claim_check.py)는 기본적으로 준비한 응답을 재생한다. 첫 실행은 `candidate`와 인용 쌍을, 조건을 뺀 실행은 `needs_review`와 두 해석을 보여 준다. 두 결과 모두 사람이 확인할 필요가 있다. `candidate`는 기존 주장과 비교할 수 있다는 뜻이다.

## 실제 모델을 연결하는 방법

직접 운영하거나 전송이 허용된 vLLM 서버에 `VLLM_BASE_URL`과 `VLLM_MODEL`을 설정한다. 인증이 필요하면 `VLLM_API_KEY`를 환경 변수로만 설정한다. [클라이언트 설정](https://github.com/nagix999/moduagent/blob/d1d883de87795c2c207eca95334ce2ae810ff91c/moduagent/models/vllm.py#L18)을 확인한다. 다음 명령은 예시 본문과 해당 출처의 내용을 두 번 전송한다.

```bash
python3 examples/claim_check.py --live
```

이 예제는 같은 모델을 서로 다른 세션에서 사용한다. 서로의 답을 보지 않아도 같은 모델이 같은 조건을 놓칠 수 있다. 중요한 결정에는 다른 모델이나 사람이 원문을 따로 확인하는 절차를 둔다.

아래 코드는 등록, 개정, 검토 중 선택한 업무에서 비교 가능한 후보만 L4에 전달한다. `editor`, `extractor`, `reviewer`는 호출자가 준비한 모델 클라이언트다. `prefetch` 인수를 빼면 L4가 직접 도구를 호출한다. `prefetch={}`를 주면 워커가 공통 근거를 미리 조회한다.

```python
from knowledge import Knowledge
from modu_runtime import run_l4

async def review(editor, extractor, reviewer):
    kb = Knowledge("review", view="compact")
    return await run_l4(
        kb, "현재 규약의 범위를 넓히는 문장이 있는지 검토해 줘.",
        model=editor, extractor=extractor, reviewer=reviewer,
        claim_input={
            "text": "파일을 옮겨도 같은 의미를 유지하면 ID를 보존한다.",
            "source_ids": ["SRC-RECORD"],
        },
        prefetch={"id": "KM-ID"},
        purpose="reference", policy="selective", impacts=["scope"],
    )
```

이미 등록한 지식은 `claim_input={"id": "KM-CLAIM"}`처럼 넘긴다. `run_l4`의 `claim_input`은 추출과 필요시 별도 검토를 실행한다. 이 인수를 생략하면 기존 L4 실행만 한다. `Knowledge.prefetch`의 `claim_input`은 [번호를 붙인 자료](tools.md#본문에서-주장을-찾는-절차)만 만든다. 직접 조회할 도구와 검토할 입력을 구별한다.

## 검토 방식 선택

먼저 호스트가 [검토 목적과 위험도](../knowledge-management/L3/quality/독립%20검토가%20필요한%20변경.md)를 지정한다. 모델은 이 설정을 변경할 수 없다.

- `run_l4`의 기본값인 `policy="selective"`에서는 출처가 부족하면 호출하지 않는다. 첫 추출에서 문제가 확인되면 추가 검토를 멈춘다. 정상적인 단순 기록은 그 결과로 비교한다. 확인할 위험이 남으면 검토자가 같은 원문으로 반례를 찾는다. `policy="always"`는 자료가 준비됐을 때 두 역할을 모두 실행한다.
- `purpose="reference"`는 문구와 근거를 검토한다. `purpose="operation"`은 업무 적용 준비까지 요청한다. 이때 독립 검토와 필수 정보 확인을 거쳐야 제안으로 진행한다. 실제 업무 도구는 실행하지 않는다.
- 자료만으로 알 수 없는 위험은 `impacts`에 넣는다. 적용 범위 `scope`, 권한 `rights`, 기한 `deadline`, 계산 `calculation`, 자동 처리 `automation`, 기준 변경 `rule_change`, 다수의 사용처 `many_users`, 복구가 어려운 조치 `hard_to_reverse`, 영향 미확인 `unknown` 중 하나 이상을 사용한다. 이 값은 검토를 추가하는 방향으로만 작동한다.
- `read_claims`만 호출하면 기존 두 응답 형식인 `paired`를 기본으로 사용한다. 새 역할과 평가 결과를 사용하려면 `policy="selective"` 또는 `policy="always"`를 지정한다. `paired`는 업무 적용 가능성을 평가하지 않는다.

[선택 코드](../review_policy.py)는 대상 분야의 출처 수와 발췌 여부, 지식의 계층 및 유형, 여러 업무에서의 사용 여부, 본문과 출처의 제한 표현, 추출한 조건과 예외를 확인한다. 같은 대상 이름을 유일한 조건으로 중복 기록한 단순 사실에는 추가 검토가 생략될 수 있다. 문구 검색으로 모든 위험을 찾을 수는 없다. 업무 영향이 불명확하면 `unknown`을 명시한다.

실행 후 `route.decision`이 `single`이면 한 번 대조했고 `independent`이면 독립 검토가 필요했던 건이다. `hold`는 자료 보완이 먼저라는 뜻이다. `route.roles_run`은 요청한 역할이며 `readings`에는 인용 검사까지 통과한 답변이 들어 있다. `reviewer_required`이면 별도 검토자 연결이 필요하다. 검토자가 없어도 단일 결과만으로 제안하는 예외는 없다.

[두 역할의 지시문](../review_prompts.py)에서 추출자는 주장과 근거를 정리한다. 검토자는 첫 답을 보지 않고 원자료부터 읽는다. `checks`에 시험한 입력과 결과를 남기고 `application.gaps`에는 실제 적용에 필요한 추가 자료를 남긴다. 이 기록은 검토자의 설명이다. 계산이나 데이터베이스 질의를 실제 수행했다는 증거로 사용하지 않는다.

## 서로 다른 수의 주장을 비교하는 방법

추출자와 검토자는 같은 [작성 규칙](../review_prompts.py)을 받는다. 상대의 답변을 볼 필요는 없다. `scope`는 조건의 결합 방식을 표시하고 `proof`는 실제 구절과 위치를 담는다. `value`에는 조건 뒤에 남는 공통 결론을 원문 그대로 둔다.

| 원문에서 확인한 관계 | 두 역할이 기록할 내용 | 대조할 때 확인하는 값 |
| --- | --- | --- |
| 어느 하나만으로 충분함 | `A 또는 B` 한 주장이나 `A`와 `B` 두 주장 | 각각의 적용 대상과 결론 |
| 둘 다 필요함 | `A 그리고 B` 한 주장에 필수 조건을 함께 또는 따로 인용 | 한 경우에 두 조건이 모두 남아 있는지 |
| 공통 예외가 있음 | 각 해당 범위 끝에 ` / 제외 X`를 쓰고 `exception`으로 인용 | 제외 대상과 예외가 적용되는 경우 |
| 같은 결론이 여러 문장에 있음 | 각 결론의 `statement`와 해당 `condition`의 위치를 함께 기록 | 각 경우의 본문 번호와 원자료 번호 |

[비교 코드](../condition_match.py)는 대상, 속성, 허용이나 의무와 결론이 같은 주장끼리 대조한다. 각 경우의 조건이 본문과 원자료 양쪽에 실제로 있고, 조건 사이의 연결어와 결론 앞의 구절까지 설명되는지 확인한다. 여러 조건의 결합 순서가 모호하거나 인용을 하나로 대응시킬 수 없으면 기존의 개별 주장 대조로 돌아간다. 조직별 동의어나 자유로운 의역의 의미를 추정하지 않는다.

`wording`의 `reason`이 `same_cases`라면 `claims`에서 두 역할의 주장 수를 볼 수 있다. `cases`의 각 항목에서 `all_of`는 함께 필요한 조건, `excluding`은 제외 대상이다. `statement`와 `exception_units`는 본문과 출처 번호의 쌍이다. 원본 답변은 `readings`에 유지한다. 일치하지 않은 주장은 `problems`에 남으며, 한 부분의 일치로 다른 문제를 해제하지 않는다.

[새 문항의 결과와 재현 방법](../tests/semantic_review/README.md)에서 모델 응답 차이를 고정했을 때의 효과와 남은 보류 사례를 확인할 수 있다.

## 중첩 조건과 여러 출처의 대조

`0.21.0`의 [비교 코드](../compound_review.py)는 본문과 원자료에서 각각 조건을 읽어 경우별로 정리한다. 두 검토자의 답변이 같아도 이 대조를 거친다. `selective`에서는 복합 조건이 독립 검토 사유가 된다. 첫 응답에서 이미 문제가 확인되면 기존 절차대로 보류할 수 있다.

- `A 그리고 (B 또는 C)`라면 `A 그리고 B`, `A 그리고 C` 두 경우가 나온다. `(A 그리고 B) 또는 C`라면 두 번째 경우에 A가 필요하지 않다. 같은 단계에 ‘그리고’와 ‘또는’이 섞여 있으면 괄호로 범위를 명시해야 한다.
- 본문과 출처에 같은 결론 구절이 있어야 한다. 다른 출처에서 대상을 명시한 추가 요건과 예외를 읽는다. 예를 들어 “좌석 예약에는 실명 확인이 추가로 필요하다”는 “좌석을 예약할 수 있다”와 연결된다. ‘좌석 취소’의 조건은 여기에 붙이지 않는다.
- 조건별 인용에는 각각의 정확한 명칭을 쓴다. 짧은 조사와 ‘충족 시’처럼 구분되는 어미는 조건 명칭에서 뺀다. ‘만’, 부정어, 비교 연산과 단위는 유지한다. 추가 조건은 ‘필수다’나 ‘필요하다’ 형태도 다룬다. 원문을 이 형식에 맞춰 임의로 고치지 않는다.

| 결과 | 읽는 방법 |
| --- | --- |
| `wording[].reason = compound_cases` | `cases`에서 경우별로 `statement`, `condition_units`, `exception_units`를 읽는다. 각 쌍은 본문 번호와 출처 번호 순이다. |
| `problems[].code = unproven_rule` | `reason`과 `units`를 확인한다. 적용 범위가 다르면 본문에만 있는 `document_only`와 출처에만 있는 `source_only`를 대조한다. |
| `counterexample` | `satisfied`는 충족한 조건, `unsatisfied`는 충족하지 않은 조건이다. `document_applies`와 `source_applies`를 확인한다. 같은 수치의 경계 포함 여부가 달라지면 `boundary`에 그 값을 남긴다. |

명시적인 조건식과 짧은 업무 규칙을 대상으로 한다. 조건식을 해석하는 범위는 괄호 8단계, 조건식 하나에 기호와 조건을 합쳐 160개, 결론별 25가지 경우까지다. 모호한 결합, 불명확한 예외, 출처의 중복이나 범위 초과는 보류한다. 설명문이 섞여 근거를 대응시키지 못하면 조건과 예외를 유지한 관련 조항을 다시 조회한다.

계약의 효력이나 개별 원자료가 현재도 유효한지는 이 코드가 판단하지 않는다. 출처의 권한과 적용 시점, 조건 간 현실적인 의존 관계를 검토자가 확인해야 한다. 진단용 반례는 명시된 조건의 충족 여부를 가정한 결과다. [실제 모델 검증 기록](../tests/compound_review/README.md)에서 원자료와 출력 예시를 볼 수 있다.

## 도입 판단과 검증 범위

**첫 적용은 사전 조회 방식의 검토 업무를 권장한다.** 운영자가 전달한 근거를 그대로 재현할 수 있고 도구 호출 지원 여부가 결과에 미치는 영향도 먼저 분리할 수 있다. 자료를 더 찾아야 하는 업무에서는 같은 요청에 직접 조회를 붙여 근거 누락과 호출 수를 비교한다.

- [런타임 시험](../tests/test_modu_runtime.py)에서 네 업무의 시작, 직접 조회와 사전 조회, 세션 분리, 검토 보류 시 제안 차단을 확인했다. vLLM 클라이언트가 만든 JSON 요청은 메모리 안에서 받아 확인했다. 실제 서버와 모델 가중치는 사용하지 않았다.
- [근거 시험](../tests/test_claim_review.py)은 원문에 없는 인용, 적용 범위 확대, 예외 누락, 허용과 의무의 차이, 검토 중 출처 변경을 다룬다. 문장의 뜻이 일치하는지 자동으로 증명할 수 없다. 말만 다르게 표현한 경우도 보류될 수 있다.
- 실서비스에 연결하기 전에는 선택한 모델의 JSON 스키마 지원과 직접 조회 시 도구 호출을 각각 시험한다. 입력 크기, 응답 지연, 보류 사유, 누락된 조건을 사람이 채점한 결과와 비교한다. 이 시험에서 모델의 정확도와 운영 비용은 측정하지 않았다.
- 연결 코드는 세션 기록 저장을 끄고 도구 추적을 비활성화한다. 호출자가 받는 검토 결과에는 본문과 원자료가 들어 있다. 모델 서버의 로그, 보관 기간과 접근 권한은 별도로 관리한다. [실행 제한](https://github.com/nagix999/moduagent/blob/d1d883de87795c2c207eca95334ce2ae810ff91c/moduagent/config.py#L46)은 각 실행에 적용되므로 전체 요청의 시간과 비용은 호스트에서 다시 제한한다.

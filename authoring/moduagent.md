---
id: GUIDE-MODUAGENT
type: guide
status: reviewed
version: 0.18.0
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

아래 코드는 독립 검토를 통과한 자료만 L4에 전달한다. `editor`, `extractor`, `reviewer`는 호출자가 준비한 모델 클라이언트다. `prefetch` 인수를 빼면 L4가 직접 도구를 호출한다. `prefetch={}`를 주면 워커가 공통 근거를 미리 조회한다.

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
    )
```

이미 등록한 지식은 `claim_input={"id": "KM-CLAIM"}`처럼 넘긴다. `run_l4`의 `claim_input`은 두 모델을 실행한다. `Knowledge.prefetch`의 `claim_input`은 [번호를 붙인 자료](tools.md#본문에서-주장을-찾는-절차)만 만든다. 직접 조회할 도구와 검토할 입력을 구별한다.

## 도입 판단과 검증 범위

**첫 적용은 사전 조회 방식의 검토 업무를 권장한다.** 운영자가 전달한 근거를 그대로 재현할 수 있고 도구 호출 지원 여부가 결과에 미치는 영향도 먼저 분리할 수 있다. 자료를 더 찾아야 하는 업무에서는 같은 요청에 직접 조회를 붙여 근거 누락과 호출 수를 비교한다.

- [런타임 시험](../tests/test_modu_runtime.py)에서 네 업무의 시작, 직접 조회와 사전 조회, 세션 분리, 검토 보류 시 제안 차단을 확인했다. vLLM 클라이언트가 만든 JSON 요청은 메모리 안에서 받아 확인했다. 실제 서버와 모델 가중치는 사용하지 않았다.
- [근거 시험](../tests/test_claim_review.py)은 원문에 없는 인용, 적용 범위 확대, 예외 누락, 허용과 의무의 차이, 검토 중 출처 변경을 다룬다. 문장의 뜻이 일치하는지 자동으로 증명할 수 없다. 말만 다르게 표현한 경우도 보류될 수 있다.
- 실서비스에 연결하기 전에는 선택한 모델의 JSON 스키마 지원과 직접 조회 시 도구 호출을 각각 시험한다. 입력 크기, 응답 지연, 보류 사유, 누락된 조건을 사람이 채점한 결과와 비교한다. 이 시험에서 모델의 정확도와 운영 비용은 측정하지 않았다.
- 연결 코드는 세션 기록 저장을 끄고 도구 추적을 비활성화한다. 호출자가 받는 검토 결과에는 본문과 원자료가 들어 있다. 모델 서버의 로그, 보관 기간과 접근 권한은 별도로 관리한다. [실행 제한](https://github.com/nagix999/moduagent/blob/d1d883de87795c2c207eca95334ce2ae810ff91c/moduagent/config.py#L46)은 각 실행에 적용되므로 전체 요청의 시간과 비용은 호스트에서 다시 제한한다.

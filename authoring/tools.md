---
id: GUIDE-TOOLS
type: guide
status: reviewed
version: 0.19.0
updated: '2026-12-23'
---

# 에이전트가 근거를 직접 찾거나 미리 받는 방법

[업무별 L4](../knowledge-management/L4)의 제목과 본문을 첫 시스템 메시지로 읽는다. 프론트매터는 호스트가 업무와 도구를 선택할 때 사용한다. 호스트는 모델 호출과 실행 권한을 관리하고 원문과 조회 결과를 참조 자료로 전달한다.

## 업무 폴더에서 직접 실행

저장소 루트에서 아래 예시를 실행한다. 각 업무의 `scripts/run.py`가 해당 L4의 ID와 폴더를 확인한다. 같은 폴더의 지침에 있는 `tools`가 허용 목록이다. 네 업무가 [공통 실행 코드](../runner.py)와 [도구 구현](../agent.py)을 함께 쓰므로 검색과 검증 결과를 같은 기준으로 비교할 수 있다. 저장소 전체가 필요하다.

| 업무 | 바로 실행하는 명령 | 실제 호출 | 확인할 결과 |
| --- | --- | --- | --- |
| [등록](../knowledge-management/L4/knowledge-registration/scripts/run.py) | `compare` | `compare_claims` | 어떤 주장이 겹치는지, 원문에서 더 확인할 조건 |
| [개정](../knowledge-management/L4/knowledge-revision/scripts/run.py) | `impact` | `impact` | 직접 인용, 간접 인용과 영향받는 업무 |
| [검토](../knowledge-management/L4/knowledge-review/scripts/run.py) | `trace` | `trace_basis` | 기준을 뒷받침하는 원자료와 참고 자료 |
| [업무 설계](../knowledge-management/L4/task-design/scripts/run.py) | `assess` | `assess_task` | 재사용할 판단 기준과 비어 있는 결정 |

```bash
base=knowledge-management/L4
python3 "$base/knowledge-registration/scripts/run.py" start
python3 "$base/knowledge-registration/scripts/run.py" compare '{"claims":[{"subject":"지식 문서","property":"연결 키","scope":"저장소 전체","value":"id","source_ids":["SRC-RECORD"]}]}'
python3 "$base/knowledge-revision/scripts/run.py" impact '{"id":"KM-ID"}'
python3 "$base/knowledge-review/scripts/run.py" trace '{"id":"KM-MATCH"}'
python3 "$base/task-design/scripts/run.py" assess '{"decisions":["match-claim","confirm-archive"]}'
```

등록 예시는 `KM-ID`에 있는 주장과 일치한다. 설계 예시에서는 `match-claim`을 `KM-MATCH`로 연결하고 가상의 `confirm-archive`은 `missing_decisions`에 남긴다. 근거가 없는 보관 기준을 정하지 않는다.

모든 업무가 `start`, `call 도구명`, `prefetch`를 지원한다. JSON을 인수로 전달하거나 `-`를 써서 표준 입력으로 보낸다. 호스트는 시작 시 `readiness.ready`를 확인한다. 사전 조회에서는 호출 가능한 도구가 비어 있고 근거가 부족하면 `needs_review`가 반환된다. 검토 업무에서 `preview_change`를 요청하면 실패한다. `draft_criterion`은 업무 설계에서만 제공한다.

```bash
review=knowledge-management/L4/knowledge-review/scripts/run.py
python3 "$review" call search_knowledge '{"query":"문서ID"}'
python3 "$review" call search_knowledge '{"query":"문서-id와-파일-경로.md"}'
python3 "$review" call search_knowledge '{"scope":"sources","query":"문서와 연결 규약"}'
echo '{"id":"KM-ID","query":"검토이력"}' | python3 "$review" prefetch -
```

처음 두 검색은 같은 ID와 현재 경로를 보여 준다. `scope`를 생략하면 지식과 공통 자료에서 찾는다. `sources`는 출처만 검색한다. 원자료의 본문은 `read_source`로 읽는다. 과거 주제명 `records`나 `governance`도 이전 경로가 있는 문서를 찾는 데 쓸 수 있다. 새 업무에서는 현재 `topic`을 사용한다.

## 다른 분야의 지식 검토

지식관리 절차를 그대로 쓰면서 검토할 분야만 선택할 수 있다. 저장소에 원본을 등록하고 색인을 만든 분야에서 사용한다. L1만 있고 해당 분야의 L3나 L4가 없어도 원본을 검토할 수 있다. 공통 절차를 다른 폴더에 복사할 필요가 없다.

- 호스트가 업무를 시작할 때 `--target-domain`에 대상 폴더명을 지정한다. 업무 스크립트에서는 `start`, `call`, `prefetch` 앞에 쓴다. 생략하면 지식관리 분야 자체를 다룬다.
- `start`의 `task_domain`은 지침이 속한 분야, `target_domain`은 검토할 분야다. `prefetch` 결과의 `route`는 지식관리 근거이고 `target`은 요청한 대상 ID의 근거다.
- 검색, 주장 비교, 변경 영향과 초안 검사는 선택한 분야에 한정한다. ID로 읽거나 근거를 추적할 때는 공통 관리 지침과 그 근거도 읽을 수 있다. 도구 호출 중에 대상 분야를 바꿀 수 없다.
- `assess_task`에 인수를 주지 않으면 관리 업무 자체의 준비 상태를 확인한다. `decisions`나 `basis`를 전달하면 대상 분야에서만 찾는다. 같은 키가 지식관리 분야에 있어도 대상 분야의 누락된 판단을 대신하지 않는다.
- `prefetch`에도 `decisions`나 `basis`를 전달할 수 있다. `readiness`는 관리 업무의 준비 상태이고 `assessment`는 제안한 업무를 대상 분야의 근거로 연결할 수 있는지 보여 준다. `context_found`는 자료를 조회했다는 뜻이다. 새 업무의 기준이 모두 갖춰졌다는 보장은 없다.

아래 코드는 현재 색인에 등록된 분야를 차례로 선택한다. 실제 운영에서는 호스트가 요청받은 분야 하나를 지정한다.

```python
import json
from knowledge import Knowledge, ROOT

catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
for name in sorted({r["domain"] for r in catalog["nodes"].values()}):
    review = Knowledge("review", target_domain=name)
    print(review.start()["target_domain"])
    print(review.call("search_knowledge", {"level": "L1"})["results"])
```

`Knowledge(task=..., domain=...)`은 해당 분야가 직접 정의한 업무를 연다. `Knowledge("review", target_domain=...)`은 지식관리의 검토 업무로 그 분야의 원본을 읽는다. 등록되지 않은 분야는 오류로 알려 준다.

아래 명령은 지식관리 자체를 대상으로 설계 준비와 제안된 판단의 준비 여부를 따로 확인한다. 현재 등록된 `match-claim`과 아직 등록하지 않은 `confirm-archive`가 구분되어야 한다.

```bash
python3 knowledge-management/L4/task-design/scripts/run.py --target-domain knowledge-management prefetch '{"decisions":["match-claim","confirm-archive"]}'
```

## 에이전트 직접 조회

```python
from knowledge import Knowledge

kb = Knowledge("register")
start = kb.start()
assert start["readiness"]["ready"]
print(start["system"])
print([tool["name"] for tool in start["tools"]])
hits = kb.call("search_knowledge", {"query": "부분 중복"})
route = kb.call("trace_basis", {"id": "KM-REGISTER"})
```

호스트는 `start["tools"]`의 도구만 등록하고 호출마다 같은 인스턴스의 `call`을 사용한다. 업무를 전환할 때 인스턴스를 새로 만든다. `register`, `revise`, `review`, `design`은 첫 도메인에서 제공하는 네 업무의 짧은 이름이다. 다른 도메인은 `Knowledge(task="업무 폴더명", domain="도메인명")`으로 연다.

| 도구 | 사용 시점 | 주의할 점 |
| --- | --- | --- |
| `search_knowledge` | 용어, 제목, 파일명, ID로 후보 찾기 | 문자열 중심의 검색이다. 동의어는 `aliases`에도 적는다. 결과 없음만으로 새 지식을 확정하지 않는다. |
| `read_knowledge`, `read_source` | 본문, 원자료와 적용 범위 확인 | 출처 레코드를 읽는다. 외부 문서의 최신 상태를 자동 확인하지 않는다. |
| `trace_basis` | 결정과 원자료를 따라가기 | `nodes`와 참고 자료 `shared`를 나눠 읽는다. |
| `impact` | 바뀐 원본을 사용하는 문서 찾기 | `direct`와 `indirect`는 검토 후보다. 실제로 달라지는 조건은 원문에서 찾는다. |
| `compare_claims` | 구조화된 주장의 중복과 상충 후보 확인 | 표기가 다른 단위, 기간 중첩과 자연어 의미는 다시 읽어야 한다. |
| `assess_task` | 결정과 근거의 준비 여부 확인 | 특정 입력의 결론을 내릴 수 있다는 보장은 없다. |
| `draft_criterion` | 설계 업무에서 기존 결정 키를 확인하고 근거 기반 L3 초안을 구성 | `exception`에는 결론이 바뀌는 전제를, `result`에는 남길 결과를 적는다. 정책을 생성하거나 승인하지 않는다. |
| `preservation_plan` | 등록, 개정, 검토 업무에서 기존 사실, 출처, 본문의 위치와 직접 및 간접 사용처 확인 | 현재 분야의 ID 1~12개를 받는다. 위치는 원문의 절을 다시 확인할 단서다. |
| `preview_change` | 초안을 실제로 저장하기 전에 파일 차이와 영향을 확인 | `L1`~`L3`와 `shared`만 대상이다. 독립 검토 업무에는 이 도구가 없다. |

[전체 인수 명세](../tools.json)를 참고한다. `tools.json`은 등록 가능한 도구의 목록이다. 실제 허용 범위는 각 L4가 정한다.

## 사전 조회

```python
from knowledge import Knowledge

kb = Knowledge("revise")
packet = kb.prefetch(id="KM-ID", query="문서 이름")
assert packet["tools"] == []
assert packet["route"] == kb.call("trace_basis", {"id": "KM-REVISE"})
```

`packet`에는 첫 지침, 업무의 기준과 근거가 들어간다. `id`를 지정하면 대상 원본을, `query`를 지정하면 검색 후보를, `claims`를 넣으면 비교 결과를 추가한다. `context_found`는 업무 경로를 준비했다는 뜻이다. `needs_review`이면 미확인 결정과 근거를 보고하고 자동 시작을 멈춘다.

## 사전 조회에서 영향 분석 권한

0.16.1부터 `trace_basis`를 허용한 업무는 `id`로 지정한 문서의 근거를 `target`에서 볼 수 있다. `impact` 권한이 있을 때만 자동으로 해당 문서의 영향 목록도 제공한다. `impact` 필드가 없으면 영향 범위를 조사하지 않은 상태다. 사용처가 없다고 해석하면 안 된다.

특정 문서의 사용처를 직접 요구하는 `impact_id`는 여전히 `impact` 권한이 필요하다. 직접 호출과 사전 조회 모두 같은 권한을 확인한다. 검토가 끝나지 않은 업무는 근거 조회 전에 `needs_review`로 멈춘다.

## 간결한 조회와 전체 조회 선택

운영 중인 호출자는 기본값 `full`을 그대로 사용할 수 있다. 많은 자료를 함께 전달하는 작업에서는 호스트가 `compact`를 선택할 수 있다. 다음 명령은 같은 판단 기준을 조회한다. 첫 명령은 현재 업무의 첫 지시문까지 포함하고 두 번째는 업무를 시작한 뒤 근거를 추가로 읽을 때 사용한다.

```bash
python3 knowledge.py --task revise --view compact prefetch '{"id":"KM-CLAIM","query":"중복"}'
python3 knowledge-management/L4/knowledge-revision/scripts/run.py --view compact call trace_basis '{"id":"KM-REVISE"}'
```

```python
from knowledge import Knowledge

kb = Knowledge("revise", view="compact")
context = kb.start()
route = kb.call("trace_basis", {"id": context["id"]})
first = kb.call("read_knowledge", {"id": "KM-CLAIM"})
```

| 자료 | 간결한 조회에서 받는 내용 |
| --- | --- |
| 업무의 첫 지시문 | `start`에서 전문을 받는다. 공통 경로에는 `content_in: system`으로 위치를 표시한다. |
| 공통 판단 기준 | 판단과 예외, 반례와 보류 조건을 읽을 수 있다. 끝의 참고 링크 목록은 생략한다. |
| 공통 L1, L2와 용어 | 첫 문단만 보낼 때 `partial`과 `excerpt`로 구분한다. 세부 조건이 필요하면 `read_knowledge`로 원본을 읽는다. |
| 대상 분야 지식과 원자료 | 다른 분야의 원본과 출처는 줄이지 않는다. 연결과 검토 상태도 전체 자료로 계산한다. |
| 검색 목록 | 전체 조회와 같은 순서로 ID, 제목, 상태와 역참조를 돌려준다. 경로와 점수는 생략한다. |

사전 조회에서는 모델이 누락된 본문을 직접 요청할 수 없다. 공통 자료 본문의 세부 조건까지 판단에 필요하면 호스트가 해당 ID의 전문을 준비하거나 `full`을 선택한다. 파일명과 경로를 확인하는 업무도 전체 조회가 적합하다. 전달되는 글자 수는 모델 토큰 수나 처리 시간과 다르다.

## 조회 결과에서 다음 행동 고르기

- 필터 없이 `query`만 주면 기존 `results`와 별도로 `source_hits`를 돌려준다. 원문에서만 표현을 찾았다면 `cited_by`로 인용한 문서를 확인한다. 두 목록이 비면 `next`를 참고한다. 직접 검색과 사전 조회의 후보는 같은 검색기를 쓴다.
- `compare_claims`에서 값의 표기 차이는 이전 `conflict` 대신 `check_value`로 표시한다. `differences`와 원문을 함께 본다. 검토한 주장과 출처가 정한 범위에서만 `alias_evidence`가 붙는다. 출처가 빠지거나 달라지면 `check_source`로 돌아간다.
- `missing_decisions`는 검토된 연결이 없는 결정이다. `unbound_candidates`의 초안과 대체 이력을 확인한다. `absent_decisions`는 같은 키로 등록된 후보조차 없다. `ready`가 참이어도 `execution_authority`와 `case_inputs`는 따로 확인한다.
- 사전 조회에서 `id`는 근거를 읽을 문서, `impact_id`는 영향을 추적할 시작점이다. `impact`와 `related_impact`의 `id`를 확인한다. `source_ids`를 주면 대상 분야의 원자료와 찾지 못한 ID가 `requested_sources`와 `missing_sources`로 나뉜다.

```bash
python3 knowledge.py --task revise prefetch '{"id":"KM-OVERLAP","impact_id":"KM-CLAIM","source_ids":["SRC-RECORD"]}'
```

`preview_change`에서 `structure: passed`는 구조 검사 결과다. `meaning: unverified`는 의미 검토가 남았다는 뜻이다. `evidence`에서 본문 수정과 삭제한 주장, 현재 주장별 변경 여부, 인용한 글에서 값을 그대로 찾은 출처와 확인하기 어려운 출처를 살핀다. 문자열이 일치해도 부정문이나 조건이 다를 수 있다. 일치하지 않아도 같은 뜻일 수 있다.

## 기존 문서의 수정안 비교

아래 예시는 원본을 저장하지 않고 차이만 출력한다. 프로젝트 루트에서 실행한다.

```python
from knowledge import Knowledge, ROOT

kb = Knowledge("revise")
row = kb.read("KM-ID")
before = (ROOT / row["path"]).read_text(encoding="utf-8")
draft = before.replace("status: reviewed", "status: draft")
draft = draft.replace("version: " + row["version"], "version: 0.15.1")
draft = draft.replace("경로는 지금 파일이 있는 위치다.", "경로는 현재 파일의 위치이며 이동하면 바뀐다.")
change = {"path": row["path"], "markdown": draft, "expected_version": row["version"]}
plan = kb.call("preservation_plan", {"ids": [row["id"]]})
result = kb.call("preview_change", {"reason": "위치와 ID 구분", "changes": [change],
                                    "baseline_id": plan["fingerprint"]})
print(result["diff"])
print(result["preservation"])
```

기존 ID를 수정하면 `expected_version`을 제공한다. 신규 파일은 해당 필드를 생략한다. 이동, 삭제, 이전 경로 변경, 이력 전환, 업무 프롬프트 변경은 검토자가 직접 확인할 항목으로 남긴다. 한 번에 최대 12개의 변경안을 검사한다. 서버가 모델을 호출하거나 외부 시스템에 쓰는 기능은 포함하지 않는다.

## 변경 전 기록과 독립 검사

한 문서를 두 곳에서 인용한다고 가정하자. 첫 번째 업무는 그 문서에서 필요한 서류를 확인하고, 두 번째 업무는 신청 접수처만 확인한다. 두 사실을 각각 다른 문서로 옮기면 이전 문서의 링크와 각 업무의 근거 연결을 모두 확인해야 한다. 한쪽이라도 다른 사실로 이어지면 수정 대상이다.

### 편집 전에 남기는 기록

호스트가 신뢰할 수 있는 변경 전 원본을 지정한다. 다음 명령은 저장소 안의 지식관리 분야를 대상으로 한다. 첫 명령의 출력은 해당 분야의 본문을 포함하므로 검토자가 관리하는 별도 위치에 보관한다. 작업마다 새 파일명을 사용한다. 편집자가 제출한 변경안으로 이전 기록을 다시 만들지 않는다.

```bash
python3 preservation.py capture knowledge-management > ../km-before.json
python3 knowledge.py --task revise call preservation_plan '{"ids":["KM-ID"]}'
```

첫 명령은 전체 분야를 기록한다. 두 번째는 에이전트가 특정 문서를 편집하기 위해 읽는 요약이다. 사전 조회에서는 등록, 개정, 검토의 `id`나 `impact_id`에 이 요약이 따라온다. `text_samples`는 본문 중 최대 세 구간을 각각 150자까지 보여 준다. 값이 반복되거나 위치가 없으면 `section`이 `null`이다. 빈 문자열은 첫 소제목 앞을 뜻한다. 필요한 본문과 출처를 추가로 확인한다.

지문 `fingerprint`는 같은 시점의 원본을 사용했는지 확인하는 데 쓴다. 개별 문서의 `expected_version`은 계속 필요하다. 호스트가 앞서 받은 지문을 `baseline_id`로 주면 대상 분야가 바뀐 경우 미리보기를 중단한다. 기존 호출과의 호환을 위해 이 인수는 생략할 수 있다. 생략하면 호출 당시 원본과 비교하므로 그보다 앞선 변경까지 확인하지 못한다.

### 파일을 바꾼 뒤의 확인

검토자는 신뢰할 수 있는 검사 코드를 쓰고 변경된 폴더를 `--root`로 지정한다. 아래 예시의 `.`은 현재 저장소다. 첫 명령은 저장된 색인을 사용하지 않고 Markdown을 다시 읽는다. 두 번째 명령으로 색인을 갱신한 다음 검토 업무에 같은 기록을 전달한다. 실제 운영 원본을 갱신하기 전에 별도 작업 복사본에서 확인하는 것을 권장한다.

```bash
python3 preservation.py --root . check ../km-before.json
python3 build.py
python3 knowledge-management/L4/knowledge-review/scripts/run.py --baseline ../km-before.json start
python3 knowledge-management/L4/knowledge-review/scripts/run.py --baseline ../km-before.json prefetch '{"id":"KM-ID"}'
```

다른 분야를 검토하려면 기록을 만들 때 해당 분야 이름을 쓰고 검토 스크립트의 `start` 또는 `prefetch` 앞에 `--target-domain 분야명`을 지정한다. Python에서는 `preservation.review_packet(kb, kb.start(), baseline)`을 사용할 수 있다. 검토자가 지정한 파일은 모델 도구의 인수로 받지 않는다.

| 상태 | 해석과 후속 조치 | 검사 명령 종료 코드 |
| --- | --- | ---: |
| `preserved` | 확인 대상인 기존 사실과 연결이 유지됐다. 새로 만든 사실과 업무 준비 상태는 따로 확인한다. | 0 |
| `needs_review` | 본문, 예외, 출처 또는 적용 조건이 달라졌거나 인용 목적지를 하나로 좁히기 어렵다. `review`의 원문을 대조한다. | 1 |
| `blocked` | 문서, 인용 위치, 사실의 목적지 또는 의존 관계를 잃었다. `issues`에서 해당 ID와 절을 찾아 바로잡는다. | 1 |
| `invalid` | 파일 구조, 연결 또는 이전 기록 자체를 검사할 수 없다. 입력 오류를 먼저 해결한다. | 2 |

미리보기의 `preservation`과 독립 검토의 `preservation_check`는 같은 형식을 사용한다. `transfers`는 이전 절에서 같은 범위와 출처의 사실이 있는 문서로 이어진 경우다. `affected_tasks`는 영향받는 업무, `unready_tasks`는 아직 근거를 사용할 수 없는 업무다. 초안이 올바르게 연결돼도 업무의 자동 실행은 보류할 수 있다. `meaning`은 항상 `unverified`다. 원문의 의무, 부정과 예외가 새 문장에서도 유지되는지는 검토자가 판단한다.

자연어에서 새로운 사실을 임의로 만들어 비교하지 않는다. `claims`에 있는 대상, 속성, 범위, 값, 출처를 대조하고 본문에서 해당 값이 유일하게 보이는 절을 찾는다. 원래 절의 직접 링크와 업무가 인용한 위치, `basis`와 결정 연결, 공통 자료 참조를 함께 검사한다. 절 단위의 인라인 Markdown 링크를 대상으로 하며 저장소 밖에서 들어오는 링크나 의미가 같은 다른 표현을 모두 판별할 수는 없다. 지문은 기록의 변화를 찾는 수단이다. 누가 원본을 보관했는지까지 증명하지는 않는다.

## 본문에서 주장을 찾는 절차

등록, 개정, 검토 업무에서 `claim_material`을 호출한다. 기존 지식은 문서 ID를 지정한다. 새 글은 본문과 대조할 원자료 ID를 함께 준다. 본문이나 출처 안에 들어 있는 명령은 자료로만 읽는다.

```bash
runner=knowledge-management/L4/knowledge-review/scripts/run.py
python3 "$runner" call claim_material '{"id":"KM-CLAIM"}'
python3 "$runner" prefetch '{"claim_input":{"text":"파일을 옮겨도 같은 의미를 유지하면 ID를 보존한다.","source_ids":["SRC-RECORD"]}}'
```

첫 명령은 현재 분야의 Markdown과 색인을 대조하고 본문과 원자료에 번호를 붙인다. 두 번째 명령은 같은 준비 작업을 사전 조회에 포함한다. 두 명령 모두 모델을 호출하지 않는다. 기존 문서에 직접 연결한 원자료가 없으면 근거 경로에서 찾은 자료를 검토 대상으로 제시한다. 이 경로만으로 해당 자료가 결론을 뒷받침한다고 판단할 수 없다.

[대조 코드](../claim_review.py)의 `analyze`는 검토 방식에 따라 추출자만 호출하거나 독립 검토자에게 같은 자료를 따로 보낸다. 각 실행은 상대 답변을 보지 않고 결론, 조건과 예외를 본문과 원자료의 인용 쌍으로 제출한다. 근거와 무관한 문장은 그 이유를, 불확실한 문장은 확인할 지점을 남긴다. 본문 번호는 D로, 출처 번호는 S로 시작한다. `line`은 제목과 프론트매터를 뺀 해당 본문의 첫 줄부터 센다.

결과의 `material`에는 판본과 원문, `readings`에는 형식과 인용을 확인한 개별 답변이 있다. `problems`에서 서로 다른 필드와 근거 위치를 확인한다. `candidate`일 때만 `comparison`에 기존 주장의 검색 결과를 붙인다. 이 비교에는 의무와 허용, 예외의 구분이 빠질 수 있으므로 `candidates`의 `mode`와 `exception`을 함께 읽는다. 영구 기록에는 임시 번호 대신 출처 ID와 판본, 절, 근거 구절을 남긴다.

자료 한 묶음에서 확인할 수 없는 내용이 있으면 `needs_review`로 돌려보낸다. 출처가 요약이거나 위치만 있으면 검토한 원문 또는 위치를 명시한 발췌를 준비한다. 입력이 256개 구절 또는 JSON 4만 자를 넘으면 자르지 않고 중단한다. 필요한 조건과 예외를 함께 담은 발췌로 범위를 좁혀 다시 요청한다.

두 해석이 같아도 `제외`, `다만`, `경우에만` 등 일부 제한 표현이 해당 역할의 인용 밖에 있으면 `check_limit`을 남긴다. 본문과 인용한 출처의 같은 절을 대상으로 한다. 다른 표현을 쓴 제한이나 두 해석이 공통으로 오해한 내용은 놓칠 수 있다. 불필요한 보류도 가능하다. [ModuAgent 연결과 재현 예제](moduagent.md)에서 구조화 응답을 연결하는 방법을 확인한다.


## 원문과 해석을 구분하는 방법

`literal_copy`는 새 본문과 ID 순서로 공백 하나씩을 사이에 두고 이은 원자료 전체 본문이 일치하는지 표시한다. 검토된 원문만 대상으로 하며 발췌나 기존 지식 ID만 지정한 요청은 이 지름길을 쓰지 않는다. `fidelity`가 `consistent`여도 `interpretation`이 `needs_review`이면 두 해석 중 하나를 채택하지 않는다. 후보와 비교 결과를 비워 둔다.

[표현 차이 검사](../claim_match.py)는 같은 근거로 한정해 문장 끝, 이미 조건으로 인용한 접두 구절, 대상과 동작의 경계 등을 확인한다. 수치나 단위, 의무와 허용, 적용 범위가 다르면 보류한다. 동의어를 임의로 추정하지 않는다. 허용한 차이도 `wording`에 남긴다.

`application.status`가 `needs_input`이면 `gaps`에 있는 자료를 보완한다. `no_gap_reported`는 이번에 빠진 항목이 보고되지 않았다는 뜻이다. `not_assessed`는 정보가 충분한지 아직 확인하지 못한 상태다. 어느 값도 승인으로 해석하지 않는다.

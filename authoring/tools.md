---
id: GUIDE-TOOLS
type: guide
status: reviewed
version: 0.12.0
updated: '2026-12-23'
---

# 에이전트가 근거를 직접 찾거나 미리 받는 방법

[업무별 L4](../knowledge-management/L4)의 제목과 본문을 첫 시스템 메시지로 읽는다. 프론트매터는 호스트가 업무와 도구를 선택할 때 사용한다. 호스트는 모델 호출과 실행 권한을 관리하고 원문과 조회 결과를 참조 자료로 전달한다.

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
| `draft_criterion` | 설계 업무에서 기존 결정 키를 확인하고 근거 기반 L3 초안을 구성 | 입력 문장은 모델이나 편집자가 제공한다. 정책을 생성하거나 승인하지 않는다. |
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

`packet`에는 첫 지침, 업무의 기준과 근거가 들어간다. `id`를 지정하면 대상 원본과 영향 목록을, `query`를 지정하면 검색 후보를, `claims`를 넣으면 비교 결과를 추가한다. `context_found`는 업무 경로를 준비했다는 뜻이다. `needs_review`이면 미확인 결정과 근거를 보고하고 자동 시작을 멈춘다.

## 기존 문서의 수정안 비교

아래 예시는 원본을 저장하지 않고 차이만 출력한다. 프로젝트 루트에서 실행한다.

```python
from knowledge import Knowledge, ROOT

kb = Knowledge("revise")
row = kb.read("KM-ID")
before = (ROOT / row["path"]).read_text(encoding="utf-8")
draft = before.replace("status: reviewed", "status: draft")
draft = draft.replace("version: " + row["version"], "version: 0.12.1")
draft = draft.replace("경로는 지금 파일이 있는 위치다.", "경로는 현재 파일의 위치이며 이동하면 바뀐다.")
change = {"path": row["path"], "markdown": draft, "expected_version": row["version"]}
print(kb.call("preview_change", {"reason": "위치와 ID 구분", "changes": [change]})["diff"])
```

기존 ID를 수정하면 `expected_version`을 제공한다. 신규 파일은 해당 필드를 생략한다. 이동, 삭제, 이력 전환, 업무 프롬프트 변경은 검토자가 직접 확인할 항목으로 남긴다. 한 번에 최대 12개의 변경안을 검사한다. 서버가 모델을 호출하거나 외부 시스템에 쓰는 기능은 포함하지 않는다.

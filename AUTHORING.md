---
id: AUTHORING
type: 작성 안내
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 지식 한 건을 추가하는 방법

새 지식은 Markdown 파일로 작성한다. 파일은 첫 줄의 `---`로 시작한다. YAML 프론트매터가 끝나면 첫 번째 제목과 본문을 쓴다. 이미 참조된 ID는 그대로 두고, 근거가 달라지면 버전과 수정일을 갱신한다.

## 실제 예시

[제품 규칙 원본](L1/rules/f5/F5-200104768.md)의 형식을 나타낸 예시다. 새 문서를 만들 때 기존 ID를 재사용하지 않는다.

```markdown
---
id: F5-200104768
level: L1
type: 제품 규칙
topic: LOG4J
origin: public_summary
waf_vendor: F5
group: BIG-IP ASM/Advanced WAF
edition: K59329043
signature: '200104768'
field: 일치 위치는 경보에서 확인
cves: [CVE-2021-44228]
basis: [CVE-2021-44228]
source_ids: [F5-JNDI]
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# F5 / 200104768

F5의 Log4j2 대응 문서에서 특정 JNDI 시그니처로 분류한 항목이다.
```

## 프론트매터 필드

| 필드 | 작성 기준 |
| --- | --- |
| `id` | 저장소 안에서 고유한 문서 ID. 파일 이름도 같은 ID를 권장한다. |
| `level`, `type`, `topic` | 지식 계층, 지식 유형, 공통 공격 유형 ID. 예를 들어 `L3`, `반례`, `SSRF`다. |
| `origin` | L1과 L2의 공개 자료 요약은 `public_summary`, L3과 L4의 제안은 `proposed`다. |
| `basis` | 근거로 삼은 지식 ID 배열. 같은 주제의 같거나 낮은 계층을 가리킨다. 순환을 허용하지 않는다. |
| `source_ids` | [출처 문서](sources)의 ID 배열. L1과 L2는 한 건 이상 필요하다. |
| `status`, `version`, `updated` | 이번 검토본의 상태는 `draft`다. 문서 버전과 작은따옴표로 감싼 ISO 날짜를 쓴다. |
| `cve`, `product` | 취약점 공지의 전체 번호와 대상 제품. 한 문서에 하나의 CVE를 둔다. |
| `waf_vendor`, `group`, `signature`, `field` | 개별 제품 규칙의 키와 적용 범위. 숫자로 보이는 ID도 문자열로 저장한다. `edition`에는 확인한 판본이나 문서 시점을 적는다. |
| `cves` | 해당 규칙에 직접 연결된 CVE 배열. 근거가 없으면 빈 배열을 쓴다. 각 CVE 문서의 ID도 `basis`에 연결한다. |
| `mentions` | 제품 공지에서 언급한 CVE 배열. 일부만 표시된 규칙 ID나 여러 취약점을 묶은 설명은 참고 자료로 남긴다. |
| `attack`, `aliases` | L2 원리 문서의 주제 표시명과 검색어 목록이다. |
| `task`, `tools` | L4의 업무 ID는 `triage`, `evaluate`, `select` 중 하나다. 시작 프롬프트의 `tools`로 호출 가능한 함수를 지정한다. |

## 자료 연결과 검토

1. [출처 원본](sources/CF-1205A.md)에 발행처, URL, 확인일, 문서 날짜가 있으면 그 날짜와 핵심 내용을 쓴다. 정정 이력에는 `superseded_by`로 후속 출처를 연결한다. 원문 전체나 실제 로그를 복사하지 않는다.
2. [CVE 원본](L1/cve/CVE-2021-44228.md)이나 [개별 규칙](L1/rules/aws/AWS-LOG4J-HEADER.md)을 추가한다. 하나의 규칙이 여러 CVE를 가리키더라도 규칙 파일은 한 개로 유지한다. 동일 제품의 같은 시그니처 키는 중복 등록하지 않는다.
3. [원리](L2/LOG4J-MECH.md), [판단 기준](L3/LOG4J-DECIDE.md), [반례](L3/LOG4J-EXCEPT.md)를 이어 준다. 새 주제는 L2 원리 하나와 업무별 L4 시작 항목 하나씩이 필요하다. [합성 비교 사례](examples/pairs/LOG4J.md)는 평가와 학습 사례 선정용으로만 작성한다.
4. 본문의 `## 근거와 출처` 아래에는 독자가 따라갈 상대 링크를 둔다. 에이전트는 그 앞쪽 본문과 프론트매터의 ID를 사용한다. 출처 문서의 외부 링크는 `[공식 자료 열기]`로 구분한다.
5. `python3 build.py`로 [색인](INDEX.md), 검색용 JSON, [콘솔 설명집](examples/console-catalog.json)을 다시 만든다. `python3 build.py --check`와 [검증 명령](README.md#새-지식-추가와-검증)을 실행한다. 생성 파일은 Markdown과 함께 커밋한다.

`L4/tools.json`은 호출 인수를 정의하는 인터페이스다. 새 도구를 추가할 때만 이 파일과 실행 코드, 허용할 업무의 시작 프롬프트를 함께 수정한다.

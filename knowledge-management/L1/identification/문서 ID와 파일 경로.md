---
id: KM-ID
type: knowledge
level: L1
domain: knowledge-management
topic: identification
origin: project
source_ids: [SRC-RECORD]
aliases: [문서 ID, 문서 식별자, 파일명, 이름 변경]
claims:
  - {subject: 지식 문서, property: 연결 키, scope: 저장소 전체, value: id, source_ids: [SRC-RECORD]}
legacy_paths:
  - knowledge-management/L1/records/문서-id와-파일-경로.md
status: reviewed
version: 0.13.0
updated: '2026-12-23'
---

# 문서 ID와 파일 경로가 가리키는 대상

**다른 문서에서 이 지식을 가리킬 때는 `id`를 쓴다.** 경로는 지금 파일이 있는 위치다. 제목을 다듬거나 폴더를 옮겨도 같은 판단을 설명한다면 ID는 그대로 둔다.

| 독자가 가진 단서 | 확인할 값 | 그 값만으로 알 수 없는 것 |
| --- | --- | --- |
| “문서 ID와 파일 경로”라는 검색어 | 제목, 별칭, 파일명 | 같은 주장을 다루는지 |
| `KM-ID` | 원본과 연결된 근거 | 과거 시점의 문구 |
| 특정 시점의 문구 | Git 커밋과 해당 시점의 파일 | 지금도 적용되는지 |

‘결제일’을 ‘입금 확인일’로 바꿀 때도 표현만 바뀌었는지 먼저 확인한다. 두 시점이 다를 수 있다면 이전 ID의 의미가 달라진다. 기존 정의의 적용 범위를 남기고 새 정의와의 관계를 설명한다.

예를 들어 `문서-id와-파일-경로.md`를 `문서 ID와 파일 경로.md`로 바꿨다. 옛 파일명은 `legacy_paths`에서 찾을 수 있다. 검색 결과의 경로는 새 파일을 가리킨다. 외부에 공유한 이전 링크는 따로 갱신한다.

근거는 [문서 규약의 식별 항목](../../sources/문서와%20연결%20규약.md#문서의-식별)이다.

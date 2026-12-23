---
id: INDEX-ALL
type: guide
status: reviewed
version: 0.12.0
updated: '2026-12-23'
---

# 전체 지식 색인

[L1 사실과 명세](#l1-사실과-명세) / [L2 원리와 관계](#l2-원리와-관계) / [L3 판단 기준](#l3-판단-기준) / [L4 업무 지침](#l4-업무-지침) / [공통 자료](#공통-자료)

도메인별 보기  [knowledge-management](knowledge-management/INDEX.md)

## L1 사실과 명세

| 문서 | 도메인 | ID | 상태 |
| --- | --- | --- | --- |
| [문서 검토 상태와 업무를 시작할 수 있는 조건](knowledge-management/L1/governance/문서-상태와-업무-준비-상태.md) | knowledge-management | `KM-STATE` | 검토 완료 |
| [에이전트가 제안할 수 있는 변경과 검토자의 권한](knowledge-management/L1/governance/변경안과-발행-권한.md) | knowledge-management | `KM-AUTH` | 검토 완료 |
| [문서 ID와 파일 경로가 가리키는 대상](knowledge-management/L1/records/문서-id와-파일-경로.md) | knowledge-management | `KM-ID` | 검토 완료 |
| [두 주장을 비교할 때 기록할 대상과 조건](knowledge-management/L1/records/주장의-대상과-적용-범위.md) | knowledge-management | `KM-CLAIM` | 검토 완료 |
| [판단 근거, 원출처와 참고 자료를 연결하는 필드](knowledge-management/L1/records/판단-근거와-참고-자료의-연결.md) | knowledge-management | `KM-LINK` | 검토 완료 |

## L2 원리와 관계

| 문서 | 도메인 | ID | 상태 |
| --- | --- | --- | --- |
| [원문이 바뀔 때 다시 검토할 판단을 찾는 방법](knowledge-management/L2/governance/출처-변경이-판단에-미치는-영향.md) | knowledge-management | `KM-IMPACT` | 검토 완료 |
| [문장이 비슷해도 수정할 범위가 달라지는 이유](knowledge-management/L2/records/같은-주장과-부분-중복의-구분.md) | knowledge-management | `KM-OVERLAP` | 검토 완료 |
| [문서를 나누거나 합칠 때 기존 인용의 의미가 달라지는 과정](knowledge-management/L2/records/문서-분리와-통합이-인용에-미치는-영향.md) | knowledge-management | `KM-IDENTITY` | 검토 완료 |
| [업무가 달라도 같은 판단 기준을 다시 쓸 수 있는 이유](knowledge-management/L2/task-design/업무-결정과-판단-기준의-관계.md) | knowledge-management | `KM-DECISION` | 검토 완료 |

## L3 판단 기준

| 문서 | 도메인 | ID | 상태 |
| --- | --- | --- | --- |
| [근거가 달라졌을 때 다시 검토할 문서를 고르는 기준](knowledge-management/L3/governance/변경-영향과-재검토-범위.md) | knowledge-management | `KM-RECHECK` | 검토 완료 |
| [지식 변경안을 채택하거나 보류하는 기준](knowledge-management/L3/governance/변경안의-채택과-보류.md) | knowledge-management | `KM-ACCEPT` | 검토 완료 |
| [기존 주장과 새 자료가 겹치는 범위를 판단하는 기준](knowledge-management/L3/records/같은-주장과-새로운-조건의-구분.md) | knowledge-management | `KM-MATCH` | 검토 완료 |
| [한 문서를 보완할 때와 여러 문서로 나눌 때의 판단 기준](knowledge-management/L3/records/보완-분리-통합의-선택.md) | knowledge-management | `KM-SHAPE` | 검토 완료 |
| [두 자료가 다른 값을 제시할 때 적용할 출처를 고르는 기준](knowledge-management/L3/records/상충하는-출처의-적용-범위.md) | knowledge-management | `KM-SOURCE` | 검토 완료 |
| [새 업무에 기존 판단 기준을 그대로 쓸 수 있는 조건](knowledge-management/L3/task-design/기존-판단-기준의-재사용과-신설.md) | knowledge-management | `KM-FIT` | 검토 완료 |

## L4 업무 지침

| 문서 | 도메인 | ID | 상태 |
| --- | --- | --- | --- |
| [새 자료에서 기존 지식에 없는 내용을 찾아 등록하는 절차](knowledge-management/L4/knowledge-registration/기존-지식과-대조한-뒤-등록하기.md) | knowledge-management | `KM-REGISTER` | 준비됨 |
| [변경안을 원문과 대조하고 반례로 검토하는 절차](knowledge-management/L4/knowledge-review/변경안의-근거와-반례-검토하기.md) | knowledge-management | `KM-REVIEW` | 준비됨 |
| [기존 지식을 보완하고 필요할 때 나누거나 합치는 절차](knowledge-management/L4/knowledge-revision/변경된-조건과-기존-인용-검토하기.md) | knowledge-management | `KM-REVISE` | 준비됨 |
| [새 업무에 필요한 근거와 판단 기준을 설계하는 절차](knowledge-management/L4/task-design/업무에-필요한-판단과-근거-설계하기.md) | knowledge-management | `KM-DESIGN` | 준비됨 |

## 공통 자료

| 문서 | 도메인 | ID | 상태 |
| --- | --- | --- | --- |
| [변경안별 검토 이력의 한 행과 식별자](knowledge-management/shared/dataset/지식-변경안별-검토-기록.md) | knowledge-management | `DATA-REVIEW` | 검토 완료 |
| [기간 중 채택을 한 번 이상 제안한 변경안 수](knowledge-management/shared/metric/채택을-제안한-변경안-수.md) | knowledge-management | `METRIC-ACCEPT` | 검토 완료 |
| [검토 이력에서 채택 제안을 받은 변경안 수를 계산하는 SQL](knowledge-management/shared/query/채택-제안-변경안-집계.md) | knowledge-management | `QUERY-ACCEPT` | 검토 완료 |
| [주장과 근거의 차이](knowledge-management/shared/term/주장과-근거의-차이.md) | knowledge-management | `TERM-CLAIM` | 검토 완료 |

## 원자료

- [지식 변경과 업무 실행에 적용하는 저장소 규약](knowledge-management/sources/검토와-업무-실행-규약.md) (`SRC-WORK`)
- [이 저장소에서 문서와 연결을 저장하는 규약](knowledge-management/sources/문서와-연결-규약.md) (`SRC-RECORD`)

---
id: GUIDE-SHARED
type: guide
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# 여러 업무에서 함께 읽는 자료

분석가와 에이전트가 **같은 용어와 집계 단위**로 대화할 수 있도록 정의와 구현을 분리한다. `shared/<domain>/<type>/` 아래에 두며 `level`은 생략한다. 특정 주제의 근거를 설명할 때는 L1~L4에서 해당 자료의 ID를 참조한다.

## 차단 통계를 읽는 순서

‘React2Shell 차단 건수’라는 표현만으로는 규칙이 일치한 요청을 세는지, 그 규칙이 실제 차단 사유에 포함된 요청을 세는지 알 수 없다. 먼저 보고할 수치를 정한다.

| 순서 | 열어 볼 문서 | 독자가 확인할 내용 |
| --- | --- | --- |
| 1 | [요청 차단](cybersecurity/term/waf-요청-차단과-차단-사유.md) | 최종 조치와 규칙별 사유의 차이 |
| 2 | [차단 요청 수](cybersecurity/metric/react2shell-규칙이-일치한-차단-요청-수.md) | 시간 범위, 중복 제거와 원인 미확인 처리 |
| 3 | [요청 마트](cybersecurity/dataset/요청별-waf-최종-조치.md)와 [규칙 일치 마트](cybersecurity/dataset/요청과-규칙별-일치-내역.md) | 한 행의 의미, 두 표를 연결하는 키와 일대다 관계 |
| 4 | [SQLite 조회](cybersecurity/query/react2shell-차단-요청과-사유별-집계.md) | 처리 키별로 묶은 뒤 확인된 원인과 미확인을 따로 세는 구현 |

위 자료가 이 예제의 시맨틱 레이어를 구성한다. 조직에서 승인한 스키마나 특정 제품의 원시 필드로 사용하지 않는다. 데이터는 합성 시험에서만 생성한다. 조회 수치로 특정 경보의 공격 의도를 역추론하지 않는다.

## 읽기 도구

```bash
python3 knowledge.py call search_knowledge '{"scope":"shared","kind":"metric"}'
python3 knowledge.py call read_knowledge '{"id":"METRIC-RSC-BLOCKED"}'
python3 knowledge.py prefetch '{"shared_id":"QUERY-RSC-BLOCKED"}'
```

직접 조회에서는 필요한 ID만 읽는다. 사전 조회에서는 지정한 자료가 참조하는 공통 자료도 중복 없이 반환한다. 두 방식 모두 운영 데이터에 접근하거나 조회문을 실행하지 않는다.

[유형 사전](../types/README.md) / [작성법](../AUTHORING.md) / [시작 화면](../README.md)

---
id: RSC-PENTA-FLOW
level: L2
type: 제품 해석
topic: RSC
origin: public_summary
waf_vendor: Penta Security
basis:
- RSC-PENTA-TOPIC
- RSC-PENTA-LOG
- RSC-PENTA-POLICY
- RSC-7
source_ids:
- PENTA-LOG
- PENTA-RSC
- PENTA-COCEP
- PENTA-FAQ
- REACT
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WAPPLES가 표시한 구간과 도움말 서버가 읽은 값의 관계

**문서 이름을 본 방화벽과 검색어를 읽은 서버는 같은 요청의 서로 다른 부분을 설명할 수 있다.** 둘의 관계를 알려면 표시된 위치를 서비스가 해석하는 입력 이름에 연결해야 한다.

## 두 입력이 한 줄에 담기는 과정

다음은 설명을 위한 합성 요청이다. 도움말 화면에서 문서 이름은 `label`에, 검색어는 `argument`에 보낸다. 서버는 검색어를 문자열로 만들어 함수에 넘긴다. 화면에 문서 제목이 보안 용어로 표시되는 것과 검색어를 만드는 도중 별도 서버 작업이 요청되는 것은 서로 다른 동작이다. (`RSC-7`)

`label=Guide&argument=[기록에서 제거]`

Control Center에서 탐지 위치와 이유를 확인할 수 있다. 이때 아래 세 자료의 작성자가 다르다. (`RSC-PENTA-LOG`)

| 자료 | 남긴 주체 | 알 수 있는 내용 |
| --- | --- | --- |
| 경보의 짧은 발췌 | 경보를 전달한 수집 과정 | 어느 글자가 요약에 남았는지 |
| 표시된 구간과 탐지 사유 | WAPPLES의 탐지 기록 | 어떤 부분을 어떤 이유로 지목했는지 |
| 함수 진입 전 처리 기록 | 애플리케이션 또는 격리 분석 환경 | 그 입력으로 어떤 동작이 일어났는지 |

## 같은 구간을 봐도 따로 남는 결론

방화벽과 격리 기록이 모두 `argument`를 가리키면 그 입력을 중심으로 조사한다. 표시만 있고 처리 기록이 없다면 잘못 입력한 검색어와 비정상적인 작업 요청을 가르기 어렵다. 반대로 방화벽이 `label`을 지목했어도 `argument`의 독립적인 관측까지 버릴 이유는 없다.

룰의 적용 여부와 대응 수위는 정책에서 정한다. 탐지 근거가 가리킨 입력, 실제 차단 사유, 공격 여부는 각각 기록한다. 외부 해설의 취약점 이름으로 빈칸을 채우지 않는다. (`RSC-PENTA-POLICY`, `RSC-PENTA-TOPIC`)

## 근거와 출처

- [RSC-PENTA-TOPIC / 펜타시큐리티의 React2Shell 해설과 WAPPLES 규칙 식별 범위](../L1/facts/RSC-PENTA-TOPIC.md)
- [RSC-PENTA-LOG / WAPPLES 탐지 상세에서 구분할 입력 위치와 탐지 사유](../L1/facts/RSC-PENTA-LOG.md)
- [RSC-PENTA-POLICY / WAPPLES에서 탐지한 룰과 차단을 결정한 정책](../L1/facts/RSC-PENTA-POLICY.md)
- [RSC-7 / React2Shell / 취약점 원리](RSC-7.md)
- [PENTA-LOG / WAPPLES Control Center의 탐지 구간과 근거 표시](../sources/PENTA-LOG.md)
- [PENTA-RSC / 펜타시큐리티의 React2Shell 영향 분석](../sources/PENTA-RSC.md)
- [PENTA-COCEP / WAPPLES 논리 기반 탐지 엔진의 역할](../sources/PENTA-COCEP.md)
- [PENTA-FAQ / WAPPLES 보안 정책의 룰 적용 여부와 대응 수위](../sources/PENTA-FAQ.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)

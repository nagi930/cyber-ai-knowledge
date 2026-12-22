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
- RSC-7
source_ids:
- PENTA-RSC
- PENTA-LOG
- REACT
status: draft
version: 0.7.0
updated: '2026-12-22'
---

# 펜타시큐리티 WAPPLES / 탐지와 서버 처리의 연결

## 로그 종류에 따라 답할 수 있는 질문

벤더의 React2Shell 분석은 서버의 노출 조건을 설명한다. WAPPLES에서 개별 요청이 왜 탐지됐는지는 탐지 로그가 담당한다. 웹 로그로 요청을 좁히고 탐지 사유와 스트림에서 지목한 부분을 확인한 뒤 감사 이력으로 당시 정책 변경을 확인하는 세 관측은 역할이 다르다.

## 사유와 화면의 범위

탐지 설명에 붙은 문자열은 화면에서 표시된 구간이다. 수집 과정에서 숨기거나 잘라낸 입력의 내용을 복구해 주지 않는다. 같은 URI에 요청이 여러 건이면 URI를 기준으로 찾은 후보 중 어떤 요청인지 추가 식별이 필요하다.

## 서버 처리와 비교할 위치

RSC-7에서 설명하는 서버 함수 인수 복원은 애플리케이션 함수가 값을 쓰기 전의 처리다. WAF에서 관측한 HTTP 구간과 복원기에 전달되는 인수는 표현이 다를 수 있다. 대응을 검토하려면 같은 요청, 같은 필드와 그 사이의 변환을 확인해야 한다. 같은 문자열의 등장만으로 처리 단계가 연결되지는 않는다.

## 근거와 출처

- [RSC-PENTA-TOPIC / 펜타시큐리티의 취약점 분석이 뒷받침하는 범위](../L1/facts/RSC-PENTA-TOPIC.md)
- [RSC-PENTA-LOG / WAPPLES 탐지 사유와 원문 구간의 출처](../L1/facts/RSC-PENTA-LOG.md)
- [RSC-7 / React2Shell / 취약점 원리](RSC-7.md)
- [PENTA-RSC / 펜타시큐리티의 React2Shell 영향 분석](../sources/PENTA-RSC.md)
- [PENTA-LOG / WAPPLES Control Center의 로그와 탐지 근거](../sources/PENTA-LOG.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)

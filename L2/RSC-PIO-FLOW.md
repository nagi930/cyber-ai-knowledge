---
id: RSC-PIO-FLOW
level: L2
type: 제품 해석
topic: RSC
origin: public_summary
waf_vendor: PIOLINK
basis:
- RSC-PIO-NOTICE
- RSC-PIO-LOG
- RSC-PIO-APPLY
- RSC-7
source_ids:
- PIO-RSC
- PIO-LOGS
- PIO-PAIR
- PIO-ENGINE
- REACT
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WEBFRONT-K 배포 공지에서 요청 한 건의 차단 사유까지

“전용 시그니처가 이미 나왔는데 왜 차단 원인을 모른다고 합니까?”라는 질문에는 **배포, 현장 적용, 이번 요청에서의 동작을 각각 누가 기록했는지** 설명하면 된다. 세 기록이 생기는 시점부터 다르다.

## 한 번의 차단에 이르는 과정

1. 파이오링크가 공격의 특징을 찾는 시그니처를 제공한다. 이때부터 운영팀은 해당 제품의 배포 내역을 찾을 수 있다. 발표일은 각 고객이 시그니처를 켠 날을 알려 주지 않는다. (`RSC-PIO-NOTICE`)
2. 운영팀이 장비에 변경을 적용한다. 두 대가 같은 서비스를 보호한다면 이 요청을 받은 장비와 당시 서비스가 사용한 정책을 찾는다. 설치가 끝났어도 그 정책에서 사용하지 않았다면 이번 요청을 검사한 기준으로 볼 수 없다. (`RSC-PIO-APPLY`)
3. 방화벽이 요청을 검사하고 조치를 남긴다. 전용 시그니처가 작동할 수 있었어도 다른 기준이 먼저 요청을 막았을 수 있다. 보안 로그에서 어떤 탐지 결과가 이 요청을 막는 데 쓰였는지 찾는다. (`RSC-PIO-LOG`)

## 방화벽에서 멈춘 조사와 계속할 수 있는 조사

도움말 검색 기능은 보통 본문에서 검색어를 읽고 문자열로 만들어 검색 함수에 넘긴다. 사용자가 보안 문서 제목을 검색하는 경우에도 취약점 이름이 본문에 들어올 수 있다. 그 단어를 발견한 것만으로는 검색어가 어떻게 쓰였는지 모른다.

반면 같은 입력을 별도로 보관했다면 격리 분석 기록과 정상 검색의 동작을 비교할 수 있다. 검색어를 만드는 도중 검색과 무관한 작업이 요청됐다면 차단 사유가 빠져 있어도 공격 시도를 뒷받침할 수 있다. 격리 분석은 운영 서버가 그 요청을 받았다는 증거가 되지 않는다. (`RSC-7`)

## 근거와 출처

- [RSC-PIO-NOTICE / WEBFRONT-K의 React2Shell 전용 시그니처 배포 범위](../L1/facts/RSC-PIO-NOTICE.md)
- [RSC-PIO-LOG / WEBFRONT-K 보안 로그, 접근 로그와 감사 로그의 역할](../L1/facts/RSC-PIO-LOG.md)
- [RSC-PIO-APPLY / WEBFRONT-K 이중화 구성에서 적용 시각을 확인할 장비](../L1/facts/RSC-PIO-APPLY.md)
- [RSC-7 / React2Shell / 취약점 원리](RSC-7.md)
- [PIO-RSC / 파이오링크의 WEBFRONT-K 긴급 배포 발표](../sources/PIO-RSC.md)
- [PIO-LOGS / WEBFRONT-K의 로그 종류와 시각 관리](../sources/PIO-LOGS.md)
- [PIO-PAIR / WEBFRONT-K 두 대를 사용한 보험사 구축 사례](../sources/PIO-PAIR.md)
- [PIO-ENGINE / WEBFRONT-K 확장형의 두 탐지 방식](../sources/PIO-ENGINE.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)

---
id: RSC-MON-FLOW
level: L2
type: 제품 해석
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
basis:
- RSC-MON-SCOPE
- RSC-MON-736
- RSC-MON-737
- RSC-MON-738
- RSC-MON-2248
- RSC-MON-LOG
- RSC-7
source_ids:
- MON-REPORT
- MON-EN
- MON-PRODUCT
- MON-VE5
- MON-VE6
- REACT
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 대응 목록에서 실제 요청의 탐지와 차단을 구분하는 과정

보고서에서 736을 찾으면 **무엇을 방어하기 위한 패턴인지** 설명할 수 있다. 그 패턴이 실제 요청에 관여했는지 알려면 제품 판본에서 시작해 당시 설정과 요청 기록으로 범위를 좁혀야 한다.

## 같은 번호가 지나가는 세 곳

1. 보고서 4절에서 번호 옆 이름을 읽는다. 736, 737, 738은 RSC 원격 코드 실행을 명시한다. 2248은 기존 템플릿 주입 패턴으로 소개된다. 이 구분은 공개한 대응 방식에 대한 설명이다. (`RSC-MON-736`, `RSC-MON-737`, `RSC-MON-738`, `RSC-MON-2248`)
2. 현장의 제품 판본에 맞는 대장에서 패턴 이름과 연결된 취약점을 대조한다. 같은 번호만 보이면 번호 체계가 같은지 아직 모른다. 예를 들어 AIWAAP-VE v6.0.0 AWS는 정책의 개별 패턴에 연결된 CVE를 조회할 수 있다. 이때도 조회한 정책이 사건 시점의 정책인지 확인한다. (`RSC-MON-SCOPE`, `RSC-MON-LOG`)
3. 요청의 탐지 상세에서 그 패턴의 일치 여부와 실제 조치를 확인한다. 정책에서 패턴을 쓸 수 있어도 해당 입력에 일치하지 않을 수 있다. 여러 패턴이 일치했다면 어떤 결과가 차단으로 이어졌는지 다시 구별한다.

## 검색어가 만들어지는 순간

정상적인 도움말 검색은 서버가 본문을 읽어 검색어 문자열을 만든 뒤 검색 함수에 넘긴다. 공격 시도를 조사할 때 중요한 것은 그 값을 만들던 중에 일반 검색으로 설명할 수 없는 작업이 요구됐는지다. 패턴의 이름만으로 이 과정을 관찰할 수 없다.

가령 보고서의 참조 번호를 736에서 2248로 고쳐도 동일한 검색어의 격리 관측은 바뀌지 않는다. 반대로 736이 그대로여도 처리 기록이 다른 요청의 것이라면 시도 판단의 근거는 사라진다. (`RSC-7`)

## 근거와 출처

- [RSC-MON-SCOPE / 모니터랩 보고서 번호를 현장 패턴과 대조할 범위](../L1/facts/RSC-MON-SCOPE.md)
- [RSC-MON-736 / 모니터랩 보고서 736 / RSC 원격 코드 실행](../L1/facts/RSC-MON-736.md)
- [RSC-MON-737 / 모니터랩 보고서 737 / RSC 원격 코드 실행 (2)](../L1/facts/RSC-MON-737.md)
- [RSC-MON-738 / 모니터랩 보고서 738 / 유니코드 표기가 있는 RSC 원격 코드 실행 (3)](../L1/facts/RSC-MON-738.md)
- [RSC-MON-2248 / 모니터랩 보고서 2248 / 기존 JavaScript 서버 측 템플릿 주입 패턴](../L1/facts/RSC-MON-2248.md)
- [RSC-MON-LOG / AIWAF-VE의 Action 열과 AIWAAP-VE의 패턴별 CVE 조회](../L1/facts/RSC-MON-LOG.md)
- [RSC-7 / React2Shell / 취약점 원리](RSC-7.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../sources/MON-EN.md)
- [MON-PRODUCT / 모니터랩의 AIWAF 및 AIWAAP 명칭 안내](../sources/MON-PRODUCT.md)
- [MON-VE5 / AIWAF-VE v5.0.2 탐지 로그의 Action 열](../sources/MON-VE5.md)
- [MON-VE6 / AIWAAP-VE v6.0.0 AWS 사양의 패턴별 CVE 조회](../sources/MON-VE6.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)

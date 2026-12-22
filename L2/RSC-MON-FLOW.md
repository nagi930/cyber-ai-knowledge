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
version: 0.10.0
updated: '2026-12-22'
---

# 모니터랩 패턴의 공개 분류, 정책 적용과 요청별 조치의 관계

공개 보고서에서 패턴을 찾으면 방어 목적을 파악할 수 있다. 장비에 설치한 패턴이 그 항목과 일치하는지, 그 서비스에서 당시 사용했는지, 특정 요청에 어떤 조치가 내려졌는지까지 알려면 **정보가 만들어진 단계**를 따라가야 한다.

## 보고서에서 장비의 적용 상태까지

1. **공개 대응 목록** — 보고서 4절의 736, 737, 738은 RSC 원격 코드 실행을 명시한다. 2248은 기존 범용 패턴으로 소개된다. 번호와 이름은 표에서 함께 확인한다. (`MON-EN`, `MON-REPORT`)
2. **제품과 판본** — AIWAF에서 AIWAAP로 명칭이 바뀌었다는 사실은 과거 자료를 찾을 때 유용하다. 개별 설치 환경의 번호 체계는 판본별 목록으로 따로 확인한다. (`MON-PRODUCT`, `RSC-MON-SCOPE`)
3. **패턴과 정책** — AIWAAP-VE v6.0.0 AWS 사양은 내장 패턴의 CVE 조회와 정책별 활성화 설정을 설명한다. 대장에서 패턴을 찾았어도 해당 서비스의 정책에서 꺼져 있으면 그 패턴으로 검사했다고 설명할 수 없다. (`MON-VE6`)
4. **요청별 관측** — 검사에 사용한 패턴이 입력에 일치했는지, 그 일치가 차단으로 이어졌는지 차례로 확인한다. AIWAF-VE v5.0.2의 `Action`은 로그 행에 기록된 조치를 읽는 근거다. 제품 판본과 로그 행의 범위가 맞아야 해당 기록에 적용할 수 있다. (`MON-VE5`, `RSC-MON-LOG`)

## 같은 공격 유형에 여러 번호가 있는 경우

736과 737의 명칭이 비슷해도 서로 다른 행이다. 738의 표기만으로 실제 입력 변환을 설명할 수 없다. 2248의 범용 일치는 다른 종류의 입력에서도 발생할 수 있다. 이 차이는 공개 자료의 구체성을 바꾸지만 같은 입력에서 관측된 처리 동작까지 바꾸지는 않는다. (`RSC-MON-736`, `RSC-MON-737`, `RSC-MON-738`, `RSC-MON-2248`)

서버에서 호출 정보와 인수를 복원할 때 일어난 일은 입력과 연결된 처리 관측으로 판단한다. 장비 패턴명이 상세해도 그 관측을 대체하지 못한다. (`RSC-7`, `REACT`)

## 근거와 출처

- [RSC-MON-SCOPE / 모니터랩의 공개 패턴 번호와 제품별 적용 범위](../L1/facts/RSC-MON-SCOPE.md)
- [RSC-MON-736 / 모니터랩 보고서 736 / RSC 원격 코드 실행 탐지 항목](../L1/facts/RSC-MON-736.md)
- [RSC-MON-737 / 모니터랩 보고서 737 / 두 번째 RSC 원격 코드 실행 항목의 식별 범위](../L1/facts/RSC-MON-737.md)
- [RSC-MON-738 / 모니터랩 보고서 738 / 유니코드 표기의 의미와 한계](../L1/facts/RSC-MON-738.md)
- [RSC-MON-2248 / 모니터랩 보고서 2248 / 기존 JavaScript 서버 측 템플릿 주입 패턴](../L1/facts/RSC-MON-2248.md)
- [RSC-MON-LOG / AIWAF-VE의 요청별 조치와 AIWAAP-VE의 패턴별 CVE 조회 범위](../L1/facts/RSC-MON-LOG.md)
- [RSC-7 / React2Shell의 서버 함수 요청 처리 원리와 관측 한계](RSC-7.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../sources/MON-EN.md)
- [MON-PRODUCT / 모니터랩의 AIWAF 및 AIWAAP 명칭 안내](../sources/MON-PRODUCT.md)
- [MON-VE5 / AIWAF-VE v5.0.2 탐지 로그의 Action 열](../sources/MON-VE5.md)
- [MON-VE6 / AIWAAP-VE v6.0.0 AWS 사양의 패턴별 CVE 조회](../sources/MON-VE6.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)

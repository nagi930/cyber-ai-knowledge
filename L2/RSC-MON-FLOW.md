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
- RSC-7
source_ids:
- MON-REPORT
- MON-EN
- MON-PRODUCT
- REACT
status: draft
version: 0.7.0
updated: '2026-12-22'
---

# 모니터랩 AIWAF / AIWAAP / 탐지와 서버 처리의 연결

## 보고서 분류에서 현장 사건까지

대응 표의 RSC 세 항목은 취약점 계열을 설명한다. 같은 표의 기존 범용 항목은 다른 문맥에서도 등장할 수 있다. 번호가 보이는 위치가 보고서, 설치형 장비의 대장, 외부 분석기 자체의 분류 중 어디인지 알아야 같은 이름 공간에서 비교할 수 있다.

## 제품과 표현의 경계

공개 보고서의 재게시나 제품 명칭 변경은 사건 당시 정책의 복사본이 아니다. 특히 유니코드를 언급하는 표기만으로 중간 수집기에서 변환한 표시 문자열을 장비가 본 원래 입력으로 간주할 수 없다. 요청별 기록의 출처가 별도로 필요하다.

## 서버 처리와 비교할 위치

RSC-7에서 설명하는 서버 함수 인수 복원은 애플리케이션 함수가 값을 쓰기 전의 처리다. WAF에서 관측한 HTTP 구간과 복원기에 전달되는 인수는 표현이 다를 수 있다. 대응을 검토하려면 같은 요청, 같은 필드와 그 사이의 변환을 확인해야 한다. 같은 문자열의 등장만으로 처리 단계가 연결되지는 않는다.

## 근거와 출처

- [RSC-MON-SCOPE / 모니터랩의 제품 명칭과 보고서 번호의 적용 범위](../L1/facts/RSC-MON-SCOPE.md)
- [RSC-MON-736 / 모니터랩 보고서 / 736 / RSC 원격 코드 실행](../L1/facts/RSC-MON-736.md)
- [RSC-MON-737 / 모니터랩 보고서 / 737 / RSC 원격 코드 실행 (2)](../L1/facts/RSC-MON-737.md)
- [RSC-MON-738 / 모니터랩 보고서 / 738 / RSC 원격 코드 실행 (3)](../L1/facts/RSC-MON-738.md)
- [RSC-MON-2248 / 모니터랩 보고서 / 2248 / JavaScript 서버 측 템플릿 주입](../L1/facts/RSC-MON-2248.md)
- [RSC-7 / React2Shell / 취약점 원리](RSC-7.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../sources/MON-REPORT.md)
- [MON-EN / AIONCLOUD 영문 보고서의 대응 현황](../sources/MON-EN.md)
- [MON-PRODUCT / 모니터랩의 AIWAF 및 AIWAAP 명칭 안내](../sources/MON-PRODUCT.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)

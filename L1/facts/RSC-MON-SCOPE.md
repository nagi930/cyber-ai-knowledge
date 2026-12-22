---
id: RSC-MON-SCOPE
level: L1
type: 제품 공지
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
mentions:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- MON-PRODUCT
- MON-REPORT
- MON-EN
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# 모니터랩의 공개 패턴 번호와 제품별 적용 범위

모니터랩의 React2Shell 보고서에는 **공개 대응 패턴의 번호와 이름**이 나온다. 이 값은 보고서가 어떤 방어 항목을 소개했는지 확인하는 근거다. 개별 장비의 규칙 번호, 정책 적용 이력, 요청별 탐지와 조치는 각각 그 환경의 기록에서 확인할 정보다. (`MON-REPORT`, `MON-EN`, 대응 현황 4절)

## 보고서의 비교 범위

2025년 12월 보고서의 영어판과 일본어판은 같은 발표를 바탕으로 한다. 명칭을 대조할 때 함께 참고할 수 있지만 독립적인 탐지 기록 두 건으로 세지 않는다. 표에는 RSC 원격 코드 실행을 명시한 패턴과 기존 JavaScript 서버 측 템플릿 주입 패턴이 함께 등장한다. 대응 목록에 포함됐다는 이유로 모든 항목을 RSC 전용으로 볼 수 없다.

## 이름과 판본의 구분

모니터랩은 AIWAF에서 AIWAAP로 제품 명칭을 변경했다고 발표했다. 과거 제품명으로 작성한 기록을 찾는 데 쓸 수 있는 정보다. 이 사실만으로 설치형 장비, 가상 장비와 관리형 서비스의 모든 판본이 동일한 번호 체계를 사용한다고 볼 수 없다. (`MON-PRODUCT`)

현장 패턴에 적용하려면 제품과 배포 형태, 사건 당시의 소프트웨어 버전 및 패턴 갱신본이 필요하다. 보호 대상 서비스의 서버 패키지와 버전은 이 정보와 별개로 React의 영향 공지에 대조한다. (`RSC-5`)

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-PRODUCT / 모니터랩의 AIWAF 및 AIWAAP 명칭 안내](../../sources/MON-PRODUCT.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)

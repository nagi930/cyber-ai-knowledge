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
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 보고서 번호를 현장 패턴과 대조할 범위

**보고서의 736을 찾았다는 말과 장비에서 736이 작동했다는 말은 출처가 다르다.** 전자는 모니터랩이 공개한 대응 목록에서 확인한다. 후자는 이번 요청을 처리한 제품과 판본의 패턴 대장, 당시 정책과 탐지 기록에서 확인한다.

## 이름이 이어져도 다시 확인할 정보

모니터랩은 AIWAF에서 AIWAAP로의 제품 명칭 변경을 설명했다. 과거 제품명이 남은 기록을 찾을 때 유용하다. 다만 이름의 변화만으로 설치형 장비와 가상 장비, AIONCLOUD의 패턴 번호가 같은 체계라고 볼 수는 없다. 배포 형태와 버전, 조사 시점의 패턴 갱신본을 먼저 적는다. (`MON-PRODUCT`)

## 보고서 두 판본을 읽는 순서

2025년 12월 일본어판과 영문판의 대응 현황을 대조하면 RSC 원격 코드 실행 항목과 기존 범용 항목을 구분할 수 있다. 같은 보고서의 언어별 판본이므로 현장 탐지 두 건으로 세지 않는다. (`MON-REPORT`, `MON-EN`)

실습의 `report_pattern`은 분석자가 보고서를 찾아볼 때 쓰는 번호다. 장비의 `rule_ref`는 비어 있다. 취약점의 패키지 범위는 별도로 React 공지에서 확인한다. (`RSC-5`)

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-PRODUCT / 모니터랩의 AIWAF 및 AIWAAP 명칭 안내](../../sources/MON-PRODUCT.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)

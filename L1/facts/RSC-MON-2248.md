---
id: RSC-MON-2248
level: L1
type: 보고서 패턴
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
mentions:
- CVE-2025-55182
pattern_id: '2248'
pattern_scope: generic
basis:
- RSC-5
source_ids:
- MON-REPORT
- MON-EN
status: draft
version: 0.7.0
updated: '2026-12-22'
---

# 모니터랩 보고서 / 2248 / JavaScript 서버 측 템플릿 주입

대응 현황 4절의 `2248`은 JavaScript 서버 측 템플릿 주입 항목이다. 보고서가 기존 방어 수단으로 설명한 범용 항목이다. 다른 템플릿 입력에서도 등장할 수 있다. 이 번호 하나로 RSC 전용 탐지나 CVE를 확정하지 않는다.

이 번호는 보고서의 분류를 찾아가기 위한 참조다. 장비의 전체 규칙 ID로 등록하지 않는다. 대조할 때에는 제품군, 업데이트 판본, 대장의 규칙명과 사건 시점의 정책을 함께 보존한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / AIONCLOUD 영문 보고서의 대응 현황](../../sources/MON-EN.md)

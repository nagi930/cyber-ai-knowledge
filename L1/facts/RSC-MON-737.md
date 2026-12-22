---
id: RSC-MON-737
level: L1
type: 보고서 패턴
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
mentions:
- CVE-2025-55182
pattern_id: '737'
pattern_scope: rsc
basis:
- RSC-5
source_ids:
- MON-REPORT
- MON-EN
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# 모니터랩 보고서 737 / 두 번째 RSC 원격 코드 실행 항목의 식별 범위

모니터랩 보고서의 대응 현황 4절은 `737`을 `React Server Components Remote Code Execution (2)`로 표시한다. 같은 공격 유형을 다루는 `736`과 별도의 행으로 수록돼 있다. 번호와 괄호 안의 구분을 함께 보존해야 원문에서 해당 항목을 다시 식별할 수 있다. (`MON-EN`, `MON-REPORT`)

## 순서 표기의 해석 한계

괄호의 숫자는 공개 목록에서 항목을 구분하는 표기다. 공격 진행 단계, 우선순위, 판본 갱신 순서나 이전 패턴의 대체 관계를 설명하지 않는다. 이름의 앞부분이 같아도 서로 다른 번호의 일치 기록을 하나의 규칙으로 합칠 수 없다.

여러 번호가 한 요청에 연결될 수 있으므로 패턴 수를 곧바로 공격 횟수로 세지 않는다. 취약점의 영향 조건은 패턴의 개수나 순번과 별도로 `RSC-5`에서 확인한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)

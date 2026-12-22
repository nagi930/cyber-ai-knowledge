---
id: RSC-MON-LOG
level: L1
type: 수집 범위
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
basis: []
source_ids:
- MON-VE5
- MON-VE6
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# AIWAF-VE의 요청별 조치와 AIWAAP-VE의 패턴별 CVE 조회 범위

모니터랩의 두 가상 장비 문서는 서로 다른 판본에서 **요청에 기록된 조치**와 **보안 정책에 포함된 패턴의 용도**를 확인하는 기능을 설명한다. 어느 항목을 적용할 수 있는지 판단하려면 먼저 현장 제품의 배포 형태와 버전을 알아야 한다.

## 판본별 확인 위치

| 제품과 자료 | 확인할 기능 | 확인할 수 없는 정보 |
| --- | --- | --- |
| AIWAF-VE v5.0.2 빠른 시작 안내서 23쪽, Step 3 | `Web UI → Log analysis → Detection log view`에서 `Action` 열로 탐지와 차단 결과를 구분한다. | 안내서의 다른 공격 유형에 대한 화면으로 React2Shell 패턴의 탑재 시점이나 기본 조치를 알아낼 수 없다. (`MON-VE5`) |
| AIWAAP-VE v6.0.0 AWS 사양서 7쪽, Individual Detection Patterns 항목 | 정책에 포함된 개별 탐지 패턴의 CVE 코드를 조회할 수 있다. 정책별로 내장 패턴을 켜거나 끌 수 있다. | 조회 기능의 존재만으로 특정 패턴의 실제 대응 CVE나 당시 활성 상태가 확인되지는 않는다. (`MON-VE6`) |

## 로그에 표시된 근거의 범위

v6 AWS 사양서는 탐지 근거를 강조하는 기능과 민감정보를 마스킹하는 기능을 함께 설명한다. 표시된 문자열에 생략된 부분이 있는지는 원본 보관 범위와 표시 설정을 대조해야 한다. 표시에 남은 글자의 위치를 원래 요청의 위치로 옮기려면 변환된 범위를 알아야 한다. (`MON-VE6`, 로그 관련 항목)

v5의 메뉴 경로를 v6이나 다른 배포 형태의 화면에 그대로 적용할 근거는 없다. 이 두 자료를 결합해 하나의 장비에서 패턴 조회와 차단을 모두 확인했다고 해석할 수도 없다.

## 근거와 출처

- [MON-VE5 / AIWAF-VE v5.0.2 탐지 로그의 Action 열](../../sources/MON-VE5.md)
- [MON-VE6 / AIWAAP-VE v6.0.0 AWS 사양의 패턴별 CVE 조회](../../sources/MON-VE6.md)

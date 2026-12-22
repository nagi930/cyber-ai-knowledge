---
id: REVIEW-RSC-REGRESSION
type: 회귀 검증
topic: RSC
status: draft
version: 0.6.0
updated: '2026-12-22'
---

# React2Shell 검토 답안이 잘못된 근거를 거부하는지 확인하기

[이전 검토본](https://github.com/nagi930/cyber-ai-knowledge/tree/b9847278cae9555354b0a620a38c13caefb9d7eb)에서는 서로 다른 다섯 가지 오류를 한 건씩 넣어도 각 사본의 `--review`와 40개 테스트가 모두 통과했다. 문제는 근거가 있는 자리에 실제로 무엇이 들어 있는지 충분히 확인하지 않은 데 있었다.

## 같은 오류를 다시 넣은 결과

2026년 12월 22일에 공개 합성 자료로 재현했다. 새 검토본의 변경 없는 13개 입력은 모두 통과했다. 다음 각 행은 원본과 별개인 사본 하나에서 실행한 결과다.

| 실습 | 한 가지 변경 | v0.6.0에서 기존 답안을 거부한 이유 | 오류 코드 |
| --- | --- | --- | --- |
| [P1](incidents/WAF-024.md) | 보관본 필드를 `body.selection`에서 `body.displayName`으로 교체 | 경보의 일치 위치와 다르다. 해당 보관본은 판정에서 제외한다. | `match_location_mismatch` |
| [H1](incidents/WAF-017.md) | 대장의 CVE만 `CVE-2021-44228`로 교체 | 경보의 `CVE-2025-55182`와 충돌한다. 기존 규칙 대응은 철회하고 수집 이력은 유지한다. | `registry_cve_mismatch` |
| [P2](incidents/WAF-024.md) | 요청자 역할을 `reader`에서 `editor`로 변경 | 제출 권한이 생겨 기존 정책 위반 주장의 전제가 사라진다. | `role_permits_submission` |
| [X1](incidents/WAF-031.md) | 별도 작업 요청과 정상 대조 기록을 그대로 두고 정탐을 오탐으로 변경 | 복원 단계의 관찰로 뒷받침한 시도와 선택한 판정이 서로 맞지 않는다. | `verdict_basis_mismatch` |
| [P4](incidents/WAF-024.md) | 수집 키를 정상으로 되돌리고 요청 ID만 다르게 설정 | 충돌 상태는 같아도 실제로 다른 항목은 `request_id`다. 수집 키를 사유로 적은 답은 부정확하다. | `conflict_fields_mismatch` |

## 검증 방법

저장소 루트에서 [편집용 의존성](../requirements-dev.txt)을 설치한 뒤 실행한다.

```bash
python3 build.py --check
python3 knowledge.py check
python3 verify_mutations.py
```

[검증 스크립트](../verify_mutations.py)는 정상 상태의 단위 테스트를 먼저 실행한다. 이어서 매번 새 임시 사본에서 한 조건만 변경한다. 원본은 그대로 유지한다. 각 사본에서 해당 실습의 `--review`와 전체 단위 테스트가 모두 같은 원인으로 실패할 때만 `REJECTED`를 표시한다. 엉뚱한 오류, 변경 위치의 누락, 테스트 생략, 잘못된 답안의 통과는 검증 실패다.

[추가 테스트](../tests/test_rsc_review.py)는 같은 문자열이 같은 문자 위치에서 다른 필드로 이동하는 경우, 예외 승인 여부, 단순 형식 오류와 별도 작업 요청의 구분, 답안 교환, 차단 조치만 인용한 경우, 공개 단서가 없는 경우도 다룬다.

## 검증 결과의 범위

- [증거 도구](../evidence.py)는 충돌한 자료의 값은 제외하고 충돌 사유와 항목명만 반환한다. 다른 증거를 계속 사용할 수 있다.
- [답안 검증](../rsc_review.py)은 명시된 역할, 정책, 기능 명세, 비교 기록과 지식 경로에 근거해 합성 사례의 구조화된 주장을 검사한다. 입력에 독립적인 분석 결과가 포함된 경우 그 결과의 진위를 직접 확인하지 않는다.
- [검토 예시](incident-review.md)의 자연어 설명, 새로운 서비스의 권한 체계, 실제 모델의 분석 정확도는 별도 평가 대상이다. 공개 실습에서 오류를 찾았다는 사실로 운영 환경의 오탐률이나 탐지율을 추정할 수 없다.

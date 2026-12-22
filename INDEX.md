---
id: INDEX
type: 지식 색인
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# 지식 색인

지식 문서의 프론트매터에서 생성한 색인이다. 아래 링크로 개별 원본을 열 수 있다.

## 공격 유형별 업무 시작점

| 유형 | 원리 | 기준과 반례 | 분석 | 평가 | 선정 |
| --- | --- | --- | --- | --- | --- |
| LOG4J | [Log4j와 JNDI 관련 탐지](L2/LOG4J-MECH.md) | [판단 기준](L3/LOG4J-DECIDE.md) / [반례](L3/LOG4J-EXCEPT.md) | [LOG4J-TRIAGE](L4/triage/LOG4J-TRIAGE.md) | [LOG4J-EVALUATE](L4/evaluate/LOG4J-EVALUATE.md) | [LOG4J-SELECT](L4/select/LOG4J-SELECT.md) |
| PATH | [경로 탐색](L2/PATH-MECH.md) | [판단 기준](L3/PATH-DECIDE.md) / [반례](L3/PATH-EXCEPT.md) | [PATH-TRIAGE](L4/triage/PATH-TRIAGE.md) | [PATH-EVALUATE](L4/evaluate/PATH-EVALUATE.md) | [PATH-SELECT](L4/select/PATH-SELECT.md) |
| RSC | [React2Shell](L2/RSC-7.md) | [판단 기준](L3/RSC-8.md) / [반례](L3/RSC-9.md) / [증거 대조](L3/RSC-COMPARE.md) | [RSC-10](L4/triage/RSC-10.md) | [RSC-11](L4/evaluate/RSC-11.md) | [RSC-12](L4/select/RSC-12.md) |
| SQLI | [SQL 삽입](L2/SQLI-3.md) | [판단 기준](L3/SQLI-4.md) / [반례](L3/SQLI-5.md) | [SQLI-6](L4/triage/SQLI-6.md) | [SQLI-7](L4/evaluate/SQLI-7.md) | [SQLI-9](L4/select/SQLI-9.md) |
| SSRF | [서버 측 요청 위조](L2/SSRF-MECH.md) | [판단 기준](L3/SSRF-DECIDE.md) / [반례](L3/SSRF-EXCEPT.md) | [SSRF-TRIAGE](L4/triage/SSRF-TRIAGE.md) | [SSRF-EVALUATE](L4/evaluate/SSRF-EVALUATE.md) | [SSRF-SELECT](L4/select/SSRF-SELECT.md) |
| UPLOAD | [파일 업로드](L2/UPLOAD-MECH.md) | [판단 기준](L3/UPLOAD-DECIDE.md) / [반례](L3/UPLOAD-EXCEPT.md) | [UPLOAD-TRIAGE](L4/triage/UPLOAD-TRIAGE.md) | [UPLOAD-EVALUATE](L4/evaluate/UPLOAD-EVALUATE.md) | [UPLOAD-SELECT](L4/select/UPLOAD-SELECT.md) |
| XSS | [크로스 사이트 스크립팅](L2/XSS-3.md) | [판단 기준](L3/XSS-4.md) / [반례](L3/XSS-5.md) | [XSS-6](L4/triage/XSS-6.md) | [XSS-7](L4/evaluate/XSS-7.md) | [XSS-9](L4/select/XSS-9.md) |

## React2Shell 제품별 분석 경로

[F5](examples/f5-react2shell.md) / [파이오링크](examples/piolink-react2shell.md) / [펜타시큐리티](examples/wapples-react2shell.md) / [모니터랩](examples/monitorapp-react2shell.md) / [같은 요청의 네 가지 분석 비교](examples/vendors.md)

| 벤더 | L4 지침 | L3 기준 | L2 해석 | L1 사실 |
| --- | --- | --- | --- | --- |
| F5 | [관제](L4/triage/RSC-F5-TRIAGE.md) / [평가](L4/evaluate/RSC-F5-EVALUATE.md) / [사례 선정](L4/select/RSC-F5-SELECT.md) | [RSC-F5-CHECK](L3/RSC-F5-CHECK.md) | [RSC-F5-FLOW](L2/RSC-F5-FLOW.md) | [RSC-F5-LOG](L1/facts/RSC-F5-LOG.md), [RSC-F5-POLICY](L1/facts/RSC-F5-POLICY.md), [RSC-F5-SCOPE](L1/facts/RSC-F5-SCOPE.md), [F5-200204048](L1/rules/f5/F5-200204048.md), [F5-200204050](L1/rules/f5/F5-200204050.md) |
| MONITORAPP | [관제](L4/triage/RSC-MON-TRIAGE.md) / [평가](L4/evaluate/RSC-MON-EVALUATE.md) / [사례 선정](L4/select/RSC-MON-SELECT.md) | [RSC-MON-CHECK](L3/RSC-MON-CHECK.md) | [RSC-MON-FLOW](L2/RSC-MON-FLOW.md) | [RSC-MON-2248](L1/facts/RSC-MON-2248.md), [RSC-MON-736](L1/facts/RSC-MON-736.md), [RSC-MON-737](L1/facts/RSC-MON-737.md), [RSC-MON-738](L1/facts/RSC-MON-738.md), [RSC-MON-LOG](L1/facts/RSC-MON-LOG.md), [RSC-MON-SCOPE](L1/facts/RSC-MON-SCOPE.md) |
| Penta Security | [관제](L4/triage/RSC-PENTA-TRIAGE.md) / [평가](L4/evaluate/RSC-PENTA-EVALUATE.md) / [사례 선정](L4/select/RSC-PENTA-SELECT.md) | [RSC-PENTA-CHECK](L3/RSC-PENTA-CHECK.md) | [RSC-PENTA-FLOW](L2/RSC-PENTA-FLOW.md) | [RSC-PENTA-LOG](L1/facts/RSC-PENTA-LOG.md), [RSC-PENTA-POLICY](L1/facts/RSC-PENTA-POLICY.md), [RSC-PENTA-TOPIC](L1/facts/RSC-PENTA-TOPIC.md) |
| PIOLINK | [관제](L4/triage/RSC-PIO-TRIAGE.md) / [평가](L4/evaluate/RSC-PIO-EVALUATE.md) / [사례 선정](L4/select/RSC-PIO-SELECT.md) | [RSC-PIO-CHECK](L3/RSC-PIO-CHECK.md) | [RSC-PIO-FLOW](L2/RSC-PIO-FLOW.md) | [RSC-PIO-APPLY](L1/facts/RSC-PIO-APPLY.md), [RSC-PIO-LOG](L1/facts/RSC-PIO-LOG.md), [RSC-PIO-NOTICE](L1/facts/RSC-PIO-NOTICE.md) |

## CVE별 공지와 규칙

직접 연결에는 공개 자료에서 대응을 확인한 전체 규칙 식별자만 센다. 참고 자료에는 별도로 확인한 부분 ID나 묶음 공지가 포함된다. 0건은 이 저장소의 수집 범위를 뜻한다.

| CVE | 제품 | 유형 | 직접 연결 | 참고 자료 |
| --- | --- | --- | ---: | --- |
| [CVE-2021-26855](L1/cve/CVE-2021-26855.md) | Microsoft Exchange Server | SSRF | 0 | [SSRF-EXCHANGE](L1/facts/SSRF-EXCHANGE.md) |
| [CVE-2021-41773](L1/cve/CVE-2021-41773.md) | Apache HTTP Server | PATH | 0 | [PATH-CF](L1/facts/PATH-CF.md) |
| [CVE-2021-42013](L1/cve/CVE-2021-42013.md) | Apache HTTP Server | PATH | 0 | [PATH-CF](L1/facts/PATH-CF.md) |
| [CVE-2021-44228](L1/cve/CVE-2021-44228.md) | Apache Log4j Core | LOG4J | 9 | 없음 |
| [CVE-2021-45046](L1/cve/CVE-2021-45046.md) | Apache Log4j Core | LOG4J | 7 | 없음 |
| [CVE-2021-45105](L1/cve/CVE-2021-45105.md) | Apache Log4j Core | LOG4J | 4 | 없음 |
| [CVE-2023-34362](L1/cve/CVE-2023-34362.md) | Progress MOVEit Transfer | SQLI | 0 | 없음 |
| [CVE-2023-50164](L1/cve/CVE-2023-50164.md) | Apache Struts | UPLOAD | 0 | 없음 |
| [CVE-2024-53677](L1/cve/CVE-2024-53677.md) | Apache Struts | UPLOAD | 1 | 없음 |
| [CVE-2025-55182](L1/cve/RSC-5.md) | React Server Components | RSC | 3 | [RSC-1](L1/facts/RSC-1.md), [RSC-F5-SCOPE](L1/facts/RSC-F5-SCOPE.md), [RSC-MON-2248](L1/facts/RSC-MON-2248.md), [RSC-MON-736](L1/facts/RSC-MON-736.md), [RSC-MON-737](L1/facts/RSC-MON-737.md), [RSC-MON-738](L1/facts/RSC-MON-738.md), [RSC-MON-SCOPE](L1/facts/RSC-MON-SCOPE.md), [RSC-PENTA-LOG](L1/facts/RSC-PENTA-LOG.md), [RSC-PENTA-TOPIC](L1/facts/RSC-PENTA-TOPIC.md), [RSC-PIO-LOG](L1/facts/RSC-PIO-LOG.md), [RSC-PIO-NOTICE](L1/facts/RSC-PIO-NOTICE.md) |
| [CVE-2026-64638](L1/cve/CVE-2026-64638.md) | WordPress | XSS | 0 | [XSS-10](L1/facts/XSS-10.md) |

## 제품별 규칙

### AWS WAF

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [Log4JRCE_BODY](L1/rules/aws/AWS-LOG4J-BODY.md) | LOG4J | 요청 본문 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md), [CVE-2021-45046](L1/cve/CVE-2021-45046.md), [CVE-2021-45105](L1/cve/CVE-2021-45105.md) |
| [Log4JRCE_HEADER](L1/rules/aws/AWS-LOG4J-HEADER.md) | LOG4J | 헤더 이름과 값 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md), [CVE-2021-45046](L1/cve/CVE-2021-45046.md), [CVE-2021-45105](L1/cve/CVE-2021-45105.md) |
| [Log4JRCE_QUERYSTRING](L1/rules/aws/AWS-LOG4J-QUERYSTRING.md) | LOG4J | 쿼리 문자열 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md), [CVE-2021-45046](L1/cve/CVE-2021-45046.md), [CVE-2021-45105](L1/cve/CVE-2021-45105.md) |
| [Log4JRCE_URIPATH](L1/rules/aws/AWS-LOG4J-URIPATH.md) | LOG4J | URI 경로 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md), [CVE-2021-45046](L1/cve/CVE-2021-45046.md), [CVE-2021-45105](L1/cve/CVE-2021-45105.md) |
| [GenericLFI_BODY](L1/rules/aws/AWS-PATH-BODY.md) | PATH | 요청 본문 | 유형 참고 |
| [GenericLFI_QUERYARGUMENTS](L1/rules/aws/AWS-PATH-QUERYARGUMENTS.md) | PATH | 쿼리 인수 값 | 유형 참고 |
| [GenericLFI_URIPATH](L1/rules/aws/AWS-PATH-URIPATH.md) | PATH | URI 경로 | 유형 참고 |
| [ReactJSRCE_BODY](L1/rules/aws/AWS-RSC-BODY.md) | RSC | 요청 본문 | [CVE-2025-55182](L1/cve/RSC-5.md) |
| [SQLi_BODY](L1/rules/aws/AWS-SQLI-BODY.md) | SQLI | 요청 본문 | 유형 참고 |
| [SQLi_COOKIE](L1/rules/aws/AWS-SQLI-COOKIE.md) | SQLI | 쿠키 | 유형 참고 |
| [SQLi_QUERYARGUMENTS](L1/rules/aws/AWS-SQLI-QUERYARGUMENTS.md) | SQLI | 쿼리 인수 값 | 유형 참고 |
| [EC2MetaDataSSRF_BODY](L1/rules/aws/AWS-SSRF-BODY.md) | SSRF | 요청 본문 | 유형 참고 |
| [EC2MetaDataSSRF_COOKIE](L1/rules/aws/AWS-SSRF-COOKIE.md) | SSRF | 쿠키 | 유형 참고 |
| [EC2MetaDataSSRF_QUERYARGUMENTS](L1/rules/aws/AWS-SSRF-QUERYARGUMENTS.md) | SSRF | 쿼리 인수 값 | 유형 참고 |
| [EC2MetaDataSSRF_URIPATH](L1/rules/aws/AWS-SSRF-URIPATH.md) | SSRF | URI 경로 | 유형 참고 |
| [CrossSiteScripting_BODY](L1/rules/aws/AWS-XSS-BODY.md) | XSS | 요청 본문 | 유형 참고 |
| [CrossSiteScripting_COOKIE](L1/rules/aws/AWS-XSS-COOKIE.md) | XSS | 쿠키 | 유형 참고 |
| [CrossSiteScripting_HEADER](L1/rules/aws/AWS-XSS-HEADER.md) | XSS | 쿠키를 제외한 헤더 값 | 유형 참고 |
| [CrossSiteScripting_QUERYARGUMENTS](L1/rules/aws/AWS-XSS-QUERYARGUMENTS.md) | XSS | 쿼리 인수 값 | 유형 참고 |
| [CrossSiteScripting_URIPATH](L1/rules/aws/AWS-XSS-URIPATH.md) | XSS | URI 경로 | 유형 참고 |

### Cloudflare

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [0c054d4e4dd5455c9ff8f01efe5abb10](L1/rules/cloudflare/CF-LOG4J-BODY.md) | LOG4J | 본문 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md), [CVE-2021-45046](L1/cve/CVE-2021-45046.md) |
| [6b1cc72dff9746469d4695a474430f12](L1/rules/cloudflare/CF-LOG4J-HEADER.md) | LOG4J | 헤더 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md), [CVE-2021-45046](L1/cve/CVE-2021-45046.md) |
| [5f6744fa026a4638bda5b3d7d5e015dd](L1/rules/cloudflare/CF-LOG4J-URL.md) | LOG4J | URL | [CVE-2021-44228](L1/cve/CVE-2021-44228.md), [CVE-2021-45046](L1/cve/CVE-2021-45046.md) |
| [1c3d3022129c48e9bb52e953fe8ceb2f](L1/rules/cloudflare/CF-PATH-1.md) | PATH | URL 관련 항목 | 유형 참고 |
| [ca955959c4ab4b1f84f681a4d0a5c982](L1/rules/cloudflare/CF-PATH-2.md) | PATH | URL 관련 항목 | 유형 참고 |
| [100705](L1/rules/cloudflare/CF-SENTRY-LEGACY.md) | SSRF | Sentry SSRF 관련 경보 | 유형 참고 |
| [100706](L1/rules/cloudflare/CF-STRUTS-LEGACY.md) | UPLOAD | Struts 업로드 관련 경보 | [CVE-2024-53677](L1/cve/CVE-2024-53677.md) |

### F5

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [200004450](L1/rules/f5/F5-200004450.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200004451](L1/rules/f5/F5-200004451.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200004474](L1/rules/f5/F5-200004474.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104768](L1/rules/f5/F5-200104768.md) | LOG4J | 일치 위치는 경보에서 확인 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md) |
| [200104769](L1/rules/f5/F5-200104769.md) | LOG4J | 일치 위치는 경보에서 확인 | [CVE-2021-44228](L1/cve/CVE-2021-44228.md) |
| [200104770](L1/rules/f5/F5-200104770.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104771](L1/rules/f5/F5-200104771.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104772](L1/rules/f5/F5-200104772.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104773](L1/rules/f5/F5-200104773.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200204048](L1/rules/f5/F5-200204048.md) | RSC | 일치 위치는 경보에서 확인 | [CVE-2025-55182](L1/cve/RSC-5.md) |
| [200204050](L1/rules/f5/F5-200204050.md) | RSC | 일치 위치는 경보에서 확인 | [CVE-2025-55182](L1/cve/RSC-5.md) |

### OWASP CRS

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [930100](L1/rules/crs/CRS-930100.md) | PATH | 일치 변수는 경보에서 확인 | 유형 참고 |
| [930110](L1/rules/crs/CRS-930110.md) | PATH | 일치 변수는 경보에서 확인 | 유형 참고 |
| [941100](L1/rules/crs/CRS-941100.md) | XSS | 일치 변수는 경보에서 확인 | 유형 참고 |
| [941110](L1/rules/crs/CRS-941110.md) | XSS | 일치 변수는 경보에서 확인 | 유형 참고 |
| [942100](L1/rules/crs/CRS-942100.md) | SQLI | 일치 변수는 경보에서 확인 | 유형 참고 |
| [942140](L1/rules/crs/CRS-942140.md) | SQLI | 일치 변수는 경보에서 확인 | 유형 참고 |
| [944140](L1/rules/crs/CRS-944140.md) | UPLOAD | 일치 변수는 경보에서 확인 | 유형 참고 |
| [944150](L1/rules/crs/CRS-944150.md) | LOG4J | 일치 변수는 경보에서 확인 | 유형 참고 |
| [944151](L1/rules/crs/CRS-944151.md) | LOG4J | 일치 변수는 경보에서 확인 | 유형 참고 |
| [944152](L1/rules/crs/CRS-944152.md) | LOG4J | 일치 변수는 경보에서 확인 | 유형 참고 |

---
id: INDEX
type: 지식 색인
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# 지식 색인

지식 문서의 프론트매터에서 생성한 색인이다. 아래 링크로 개별 원본을 열 수 있다.

[계층 안내](AUTHORING.md) / [유형 사전](types/README.md) / [공통 자료](shared/README.md)

## 주제별 원본 디렉터리

| 주제 | 코드 | 폴더명 | L1 사실과 명세 | L2 처리 원리 | L3 판단 기준 | L4 업무 지침 |
| --- | --- | --- | --- | --- | --- | --- |
| 파일 업로드 | `UPLOAD` | `file-upload` | [L1](L1/cybersecurity/file-upload) | [L2](L2/cybersecurity/file-upload) | [L3](L3/cybersecurity/file-upload) | [L4](L4/cybersecurity/file-upload) |
| Log4j와 JNDI 관련 탐지 | `LOG4J` | `log4j` | [L1](L1/cybersecurity/log4j) | [L2](L2/cybersecurity/log4j) | [L3](L3/cybersecurity/log4j) | [L4](L4/cybersecurity/log4j) |
| 경로 탐색 | `PATH` | `path-traversal` | [L1](L1/cybersecurity/path-traversal) | [L2](L2/cybersecurity/path-traversal) | [L3](L3/cybersecurity/path-traversal) | [L4](L4/cybersecurity/path-traversal) |
| React2Shell | `RSC` | `react2shell` | [L1](L1/cybersecurity/react2shell) | [L2](L2/cybersecurity/react2shell) | [L3](L3/cybersecurity/react2shell) | [L4](L4/cybersecurity/react2shell) |
| SQL 삽입 | `SQLI` | `sql-injection` | [L1](L1/cybersecurity/sql-injection) | [L2](L2/cybersecurity/sql-injection) | [L3](L3/cybersecurity/sql-injection) | [L4](L4/cybersecurity/sql-injection) |
| 서버 측 요청 위조 | `SSRF` | `ssrf` | [L1](L1/cybersecurity/ssrf) | [L2](L2/cybersecurity/ssrf) | [L3](L3/cybersecurity/ssrf) | [L4](L4/cybersecurity/ssrf) |
| 크로스 사이트 스크립팅 | `XSS` | `xss` | [L1](L1/cybersecurity/xss) | [L2](L2/cybersecurity/xss) | [L3](L3/cybersecurity/xss) | [L4](L4/cybersecurity/xss) |

## 공격 유형별 업무 시작점

| 유형 | 원리 | 기준과 반례 | 분석 | 평가 | 선정 |
| --- | --- | --- | --- | --- | --- |
| UPLOAD | [파일 업로드](L2/cybersecurity/file-upload/업로드-파일의-저장과-후속-처리.md) | [업로드 허용 정책과 파일 검증 결과에 따른 위반 판단 기준](L3/cybersecurity/file-upload/허용-정책과-파일-검증-결과-대조.md) / [확장자와 업로드 경고만으로 파일의 저장과 실행을 판단할 수 없는 이유](L3/cybersecurity/file-upload/확장자와-경고만으로-생기는-오판.md) | [분석](L4/cybersecurity/file-upload/alert-triage/허용-형식과-검증-기록-확인.md) | [평가](L4/cybersecurity/file-upload/analysis-review/정책-위반과-실행-근거-검증.md) | [선정](L4/cybersecurity/file-upload/case-selection/파일-허용-정책별-판정-비교.md) |
| LOG4J | [Log4j와 JNDI 관련 탐지](L2/cybersecurity/log4j/요청-값의-전달과-로그-해석.md) | [Log4j 탐지에서 문서 검색과 로그 처리 유도 시도를 구분하는 기준](L3/cybersecurity/log4j/문서-검색과-로그-처리-유도-시도-구분.md) / [범용 JNDI 탐지나 Log4j 버전만으로 요청을 오판하는 경우](L3/cybersecurity/log4j/범용-jndi와-버전만으로-생기는-오판.md) | [분석](L4/cybersecurity/log4j/alert-triage/일치-구간과-서버-구성-확인.md) | [평가](L4/cybersecurity/log4j/analysis-review/cve-선택과-서버-영향-검증.md) | [선정](L4/cybersecurity/log4j/case-selection/구성요소별-영향-비교.md) |
| PATH | [경로 탐색](L2/cybersecurity/path-traversal/경로-정규화와-파일-접근-범위.md) | [상대 경로 참조와 허용 디렉터리 이탈 시도를 구분하는 기준](L3/cybersecurity/path-traversal/상대-경로와-허용-범위-이탈-구분.md) / [상위 폴더를 참조해도 허용 디렉터리를 벗어나지 않는 경우](L3/cybersecurity/path-traversal/허용-범위-안의-상위-폴더-참조.md) | [분석](L4/cybersecurity/path-traversal/alert-triage/요청-위치와-기준-디렉터리-확인.md) | [평가](L4/cybersecurity/path-traversal/analysis-review/경로-이탈과-파일-열람-근거-검증.md) | [선정](L4/cybersecurity/path-traversal/case-selection/허용-디렉터리별-접근-범위-비교.md) |
| RSC | [React2Shell](L2/cybersecurity/react2shell/서버-함수의-요청-처리와-관측-한계.md) | [React2Shell 경보에서 공격 시도와 서버 영향을 구분하는 기준](L3/cybersecurity/react2shell/공격-시도와-서버-영향-구분.md) / [같은 React2Shell 의심 입력에 대한 판정이 달라지는 조건](L3/cybersecurity/react2shell/요청-판정을-바꾸는-반례.md) / [React2Shell 의심 입력의 용도와 처리 단계별 증거 대조](L3/cybersecurity/react2shell/의심-입력의-용도와-처리-증거-대조.md) | [분석](L4/cybersecurity/react2shell/alert-triage/공통-요청과-서버-영향-근거-확인.md) | [평가](L4/cybersecurity/react2shell/analysis-review/공통-주장별-근거-검증.md) | [선정](L4/cybersecurity/react2shell/case-selection/공통-학습-과제-선정과-사례-분리.md) |
| SQLI | [SQL 삽입](L2/cybersecurity/sql-injection/입력값과-sql-매개변수의-역할.md) | [SQL 키워드 검색과 질의 조작 시도를 구분하는 기준](L3/cybersecurity/sql-injection/검색어와-질의-조작-시도-구분.md) / [쿼리에서 탐지된 SQL 삽입을 본문만으로 설명할 수 없는 이유](L3/cybersecurity/sql-injection/쿼리-탐지와-본문-기록의-불일치.md) | [분석](L4/cybersecurity/sql-injection/alert-triage/일치-필드와-입력-용도-확인.md) | [평가](L4/cybersecurity/sql-injection/analysis-review/일치-위치와-공격-판정-검증.md) | [선정](L4/cybersecurity/sql-injection/case-selection/쿼리와-본문의-일치-위치-비교.md) |
| SSRF | [서버 측 요청 위조](L2/cybersecurity/ssrf/입력한-url과-서버의-요청-목적지.md) | [같은 URL이 단순 인용과 링크 미리보기에 쓰일 때의 판정 차이](L3/cybersecurity/ssrf/url-인용과-링크-미리보기의-차이.md) / [SSRF 경보에서 URL의 용도와 목적지 제한을 판단하는 기준](L3/cybersecurity/ssrf/url의-용도와-목적지-제한-판정.md) | [분석](L4/cybersecurity/ssrf/alert-triage/목적지-지정과-제출-제한-확인.md) | [평가](L4/cybersecurity/ssrf/analysis-review/목적지-제한과-송신-근거-검증.md) | [선정](L4/cybersecurity/ssrf/case-selection/동일-url의-처리-방식-비교.md) |
| XSS | [크로스 사이트 스크립팅](L2/cybersecurity/xss/브라우저의-출력-문맥과-입력값-해석.md) | [XSS 경보에서 허용된 문서 서식과 공격 시도를 구분하는 기준](L3/cybersecurity/xss/문서-서식과-공격-시도-구분.md) / [입력 필드나 편집기 경로만으로 XSS를 오판하는 경우](L3/cybersecurity/xss/입력-필드와-편집기-경로의-해석-한계.md) | [분석](L4/cybersecurity/xss/alert-triage/일치-위치와-허용-서식-확인.md) | [평가](L4/cybersecurity/xss/analysis-review/입력-근거와-브라우저-실행-검증.md) | [선정](L4/cybersecurity/xss/case-selection/편집-본문과-서식-조각-비교.md) |

## React2Shell 제품별 분석 경로

**합성 실습** / [F5](examples/f5-react2shell.md) / [파이오링크](examples/piolink-react2shell.md) / [펜타시큐리티](examples/wapples-react2shell.md) / [모니터랩](examples/monitorapp-react2shell.md) / [같은 요청의 네 가지 분석 비교](examples/vendors.md)

| 벤더 | L4 지침 | L3 기준 | L2 해석 | L1 사실 |
| --- | --- | --- | --- | --- |
| F5 | [관제](L4/cybersecurity/react2shell/alert-triage/f5-시그니처와-위반별-조치-확인.md) / [평가](L4/cybersecurity/react2shell/analysis-review/f5-차단-사유와-운영-영향-검증.md) / [사례 선정](L4/cybersecurity/react2shell/case-selection/f5-시그니처와-차단-사유-비교-과제.md) | [RSC-F5-CHECK](L3/cybersecurity/react2shell/f5-시그니처-차단-사유-판정.md) | [RSC-F5-FLOW](L2/cybersecurity/react2shell/f5-시그니처-일치와-요청-조치-과정.md) | [RSC-F5-SCOPE](L1/cybersecurity/react2shell/facts/f5-시그니처-배포-이력과-적용-범위.md), [RSC-F5-LOG](L1/cybersecurity/react2shell/facts/f5-위반-로그의-요청-조치와-시그니처.md), [RSC-F5-POLICY](L1/cybersecurity/react2shell/facts/f5-차단-설정과-시그니처-시험-적용.md), [F5-200204048](L1/cybersecurity/react2shell/waf-signature/f5-200204048-react-서버-컴포넌트-탐지.md), [F5-200204050](L1/cybersecurity/react2shell/waf-signature/f5-200204050-nextjs-서버-컴포넌트-탐지.md) |
| Penta Security | [관제](L4/cybersecurity/react2shell/alert-triage/wapples-탐지-구간과-조치-확인.md) / [평가](L4/cybersecurity/react2shell/analysis-review/wapples-탐지-위치와-차단-사유-검증.md) / [사례 선정](L4/cybersecurity/react2shell/case-selection/wapples-탐지-구간과-요청-연결-과제.md) | [RSC-PENTA-CHECK](L3/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력-비교.md) | [RSC-PENTA-FLOW](L2/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력의-연결.md) | [RSC-PENTA-POLICY](L1/cybersecurity/react2shell/facts/wapples-규칙-적용과-대응-수위.md), [RSC-PENTA-LOG](L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md), [RSC-PENTA-TOPIC](L1/cybersecurity/react2shell/facts/펜타시큐리티-취약점-해설의-적용-범위.md) |
| PIOLINK | [관제](L4/cybersecurity/react2shell/alert-triage/webfront-k-처리-장비와-정책-적용-시점-확인.md) / [평가](L4/cybersecurity/react2shell/analysis-review/webfront-k-정책-적용-시점과-차단-근거-검증.md) / [사례 선정](L4/cybersecurity/react2shell/case-selection/webfront-k-정책-이력-해석-과제.md) | [RSC-PIO-CHECK](L3/cybersecurity/react2shell/webfront-k-전용-시그니처-차단-사유-판정.md) | [RSC-PIO-FLOW](L2/cybersecurity/react2shell/webfront-k-시그니처-배포와-차단-과정.md) | [RSC-PIO-LOG](L1/cybersecurity/react2shell/facts/webfront-k-보안-접근-감사-로그-범위.md), [RSC-PIO-APPLY](L1/cybersecurity/react2shell/facts/webfront-k-이중화-장비의-정책-적용-시점.md), [RSC-PIO-NOTICE](L1/cybersecurity/react2shell/facts/webfront-k-전용-시그니처-배포-공지.md) |
| MONITORAPP | [관제](L4/cybersecurity/react2shell/alert-triage/모니터랩-패턴-출처와-적용-판본-확인.md) / [평가](L4/cybersecurity/react2shell/analysis-review/모니터랩-패턴-출처와-조치-검증.md) / [사례 선정](L4/cybersecurity/react2shell/case-selection/모니터랩-패턴-분류와-현장-적용-과제.md) | [RSC-MON-CHECK](L3/cybersecurity/react2shell/모니터랩-패턴-출처와-차단-사유-판정.md) | [RSC-MON-FLOW](L2/cybersecurity/react2shell/모니터랩-패턴-적용과-요청별-조치.md) | [RSC-MON-2248](L1/cybersecurity/react2shell/facts/모니터랩-2248-범용-템플릿-주입-패턴.md), [RSC-MON-736](L1/cybersecurity/react2shell/facts/모니터랩-736-서버-컴포넌트-원격-실행-패턴.md), [RSC-MON-737](L1/cybersecurity/react2shell/facts/모니터랩-737-원격-실행-패턴-식별-범위.md), [RSC-MON-738](L1/cybersecurity/react2shell/facts/모니터랩-738-유니코드-표기의-의미.md), [RSC-MON-SCOPE](L1/cybersecurity/react2shell/facts/모니터랩-공개-패턴과-제품별-적용-범위.md), [RSC-MON-LOG](L1/cybersecurity/react2shell/facts/모니터랩-판본별-조치와-cve-조회.md) |

## CVE별 공지와 규칙

직접 연결에는 공개 자료에서 대응을 확인한 전체 규칙 식별자만 센다. 참고 자료에는 별도로 확인한 부분 ID나 묶음 공지가 포함된다. 0건은 이 저장소의 수집 범위를 뜻한다.

| CVE | 제품 | 유형 | 직접 연결 | 참고 자료 |
| --- | --- | --- | ---: | --- |
| [CVE-2021-26855](L1/cybersecurity/ssrf/vulnerability-advisory/exchange-cve-2021-26855-영향-범위.md) | Microsoft Exchange Server | SSRF | 0 | [SSRF-EXCHANGE](L1/cybersecurity/ssrf/facts/cloudflare-exchange-규칙별-cve-식별-한계.md) |
| [CVE-2021-41773](L1/cybersecurity/path-traversal/vulnerability-advisory/apache-http-cve-2021-41773-경로-정규화.md) | Apache HTTP Server | PATH | 0 | [PATH-CF](L1/cybersecurity/path-traversal/facts/cloudflare-apache-규칙별-cve-식별-한계.md) |
| [CVE-2021-42013](L1/cybersecurity/path-traversal/vulnerability-advisory/apache-http-cve-2021-42013-후속-수정.md) | Apache HTTP Server | PATH | 0 | [PATH-CF](L1/cybersecurity/path-traversal/facts/cloudflare-apache-규칙별-cve-식별-한계.md) |
| [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md) | Apache Log4j Core | LOG4J | 9 | 없음 |
| [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md) | Apache Log4j Core | LOG4J | 7 | 없음 |
| [CVE-2021-45105](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45105-재귀-조회.md) | Apache Log4j Core | LOG4J | 4 | 없음 |
| [CVE-2023-34362](L1/cybersecurity/sql-injection/vulnerability-advisory/moveit-transfer-cve-2023-34362-영향-범위.md) | Progress MOVEit Transfer | SQLI | 0 | 없음 |
| [CVE-2023-50164](L1/cybersecurity/file-upload/vulnerability-advisory/struts-cve-2023-50164-업로드-경로.md) | Apache Struts | UPLOAD | 0 | 없음 |
| [CVE-2024-53677](L1/cybersecurity/file-upload/vulnerability-advisory/struts-cve-2024-53677-업로드-처리기.md) | Apache Struts | UPLOAD | 1 | 없음 |
| [CVE-2025-55182](L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md) | React Server Components | RSC | 3 | [RSC-1](L1/cybersecurity/react2shell/facts/cloudflare-규칙-변경-이력.md), [RSC-F5-SCOPE](L1/cybersecurity/react2shell/facts/f5-시그니처-배포-이력과-적용-범위.md), [RSC-PENTA-LOG](L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md), [RSC-PIO-LOG](L1/cybersecurity/react2shell/facts/webfront-k-보안-접근-감사-로그-범위.md), [RSC-PIO-NOTICE](L1/cybersecurity/react2shell/facts/webfront-k-전용-시그니처-배포-공지.md), [RSC-MON-2248](L1/cybersecurity/react2shell/facts/모니터랩-2248-범용-템플릿-주입-패턴.md), [RSC-MON-736](L1/cybersecurity/react2shell/facts/모니터랩-736-서버-컴포넌트-원격-실행-패턴.md), [RSC-MON-737](L1/cybersecurity/react2shell/facts/모니터랩-737-원격-실행-패턴-식별-범위.md), [RSC-MON-738](L1/cybersecurity/react2shell/facts/모니터랩-738-유니코드-표기의-의미.md), [RSC-MON-SCOPE](L1/cybersecurity/react2shell/facts/모니터랩-공개-패턴과-제품별-적용-범위.md), [RSC-PENTA-TOPIC](L1/cybersecurity/react2shell/facts/펜타시큐리티-취약점-해설의-적용-범위.md) |
| [CVE-2026-64638](L1/cybersecurity/xss/vulnerability-advisory/wordpress-cve-2026-64638-로그인-화면.md) | WordPress | XSS | 0 | [XSS-10](L1/cybersecurity/xss/facts/cloudflare-wordpress-xss-설명-변경.md) |

## 제품별 규칙

### AWS WAF

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [Log4JRCE_URIPATH](L1/cybersecurity/log4j/waf-signature/aws-log4j-uri-경로-검사.md) | LOG4J | URI 경로 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md), [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md), [CVE-2021-45105](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45105-재귀-조회.md) |
| [Log4JRCE_BODY](L1/cybersecurity/log4j/waf-signature/aws-log4j-요청-본문-검사.md) | LOG4J | 요청 본문 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md), [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md), [CVE-2021-45105](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45105-재귀-조회.md) |
| [Log4JRCE_QUERYSTRING](L1/cybersecurity/log4j/waf-signature/aws-log4j-쿼리-문자열-검사.md) | LOG4J | 쿼리 문자열 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md), [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md), [CVE-2021-45105](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45105-재귀-조회.md) |
| [Log4JRCE_HEADER](L1/cybersecurity/log4j/waf-signature/aws-log4j-헤더-이름과-값-검사.md) | LOG4J | 헤더 이름과 값 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md), [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md), [CVE-2021-45105](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45105-재귀-조회.md) |
| [GenericLFI_URIPATH](L1/cybersecurity/path-traversal/waf-signature/aws-로컬-파일-포함-uri-경로-검사.md) | PATH | URI 경로 | 유형 참고 |
| [GenericLFI_BODY](L1/cybersecurity/path-traversal/waf-signature/aws-로컬-파일-포함-요청-본문-검사.md) | PATH | 요청 본문 | 유형 참고 |
| [GenericLFI_QUERYARGUMENTS](L1/cybersecurity/path-traversal/waf-signature/aws-로컬-파일-포함-쿼리-인수-값-검사.md) | PATH | 쿼리 인수 값 | 유형 참고 |
| [ReactJSRCE_BODY](L1/cybersecurity/react2shell/waf-signature/aws-react2shell-요청-본문-검사.md) | RSC | 요청 본문 | [CVE-2025-55182](L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md) |
| [SQLi_BODY](L1/cybersecurity/sql-injection/waf-signature/aws-sql-삽입-요청-본문-검사.md) | SQLI | 요청 본문 | 유형 참고 |
| [SQLi_COOKIE](L1/cybersecurity/sql-injection/waf-signature/aws-sql-삽입-쿠키-검사.md) | SQLI | 쿠키 | 유형 참고 |
| [SQLi_QUERYARGUMENTS](L1/cybersecurity/sql-injection/waf-signature/aws-sql-삽입-쿼리-인수-값-검사.md) | SQLI | 쿼리 인수 값 | 유형 참고 |
| [EC2MetaDataSSRF_URIPATH](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-uri-경로-검사.md) | SSRF | URI 경로 | 유형 참고 |
| [EC2MetaDataSSRF_BODY](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-요청-본문-검사.md) | SSRF | 요청 본문 | 유형 참고 |
| [EC2MetaDataSSRF_COOKIE](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-쿠키-검사.md) | SSRF | 쿠키 | 유형 참고 |
| [EC2MetaDataSSRF_QUERYARGUMENTS](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-쿼리-인수-값-검사.md) | SSRF | 쿼리 인수 값 | 유형 참고 |
| [CrossSiteScripting_URIPATH](L1/cybersecurity/xss/waf-signature/aws-xss-uri-경로-검사.md) | XSS | URI 경로 | 유형 참고 |
| [CrossSiteScripting_BODY](L1/cybersecurity/xss/waf-signature/aws-xss-요청-본문-검사.md) | XSS | 요청 본문 | 유형 참고 |
| [CrossSiteScripting_COOKIE](L1/cybersecurity/xss/waf-signature/aws-xss-쿠키-검사.md) | XSS | 쿠키 | 유형 참고 |
| [CrossSiteScripting_HEADER](L1/cybersecurity/xss/waf-signature/aws-xss-쿠키를-제외한-헤더-값-검사.md) | XSS | 쿠키를 제외한 헤더 값 | 유형 참고 |
| [CrossSiteScripting_QUERYARGUMENTS](L1/cybersecurity/xss/waf-signature/aws-xss-쿼리-인수-값-검사.md) | XSS | 쿼리 인수 값 | 유형 참고 |

### Cloudflare

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [100706](L1/cybersecurity/file-upload/waf-signature/cloudflare-struts-업로드-기존-규칙-100706.md) | UPLOAD | Struts 업로드 관련 경보 | [CVE-2024-53677](L1/cybersecurity/file-upload/vulnerability-advisory/struts-cve-2024-53677-업로드-처리기.md) |
| [5f6744fa026a4638bda5b3d7d5e015dd](L1/cybersecurity/log4j/waf-signature/cloudflare-log4j-url-검사.md) | LOG4J | URL | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md), [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md) |
| [0c054d4e4dd5455c9ff8f01efe5abb10](L1/cybersecurity/log4j/waf-signature/cloudflare-log4j-본문-검사.md) | LOG4J | 본문 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md), [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md) |
| [6b1cc72dff9746469d4695a474430f12](L1/cybersecurity/log4j/waf-signature/cloudflare-log4j-헤더-검사.md) | LOG4J | 헤더 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md), [CVE-2021-45046](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md) |
| [1c3d3022129c48e9bb52e953fe8ceb2f](L1/cybersecurity/path-traversal/waf-signature/cloudflare-apache-경로-탐색-1c3d3022129c48e9bb52e953fe8ceb2f.md) | PATH | URL 관련 항목 | 유형 참고 |
| [ca955959c4ab4b1f84f681a4d0a5c982](L1/cybersecurity/path-traversal/waf-signature/cloudflare-apache-경로-탐색-ca955959c4ab4b1f84f681a4d0a5c982.md) | PATH | URL 관련 항목 | 유형 참고 |
| [100705](L1/cybersecurity/ssrf/waf-signature/cloudflare-sentry-ssrf-기존-규칙-100705.md) | SSRF | Sentry SSRF 관련 경보 | 유형 참고 |

### F5

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [200004450](L1/cybersecurity/log4j/waf-signature/f5-200004450-범용-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200004451](L1/cybersecurity/log4j/waf-signature/f5-200004451-범용-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200004474](L1/cybersecurity/log4j/waf-signature/f5-200004474-범용-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104768](L1/cybersecurity/log4j/waf-signature/f5-200104768-log4j-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md) |
| [200104769](L1/cybersecurity/log4j/waf-signature/f5-200104769-log4j-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | [CVE-2021-44228](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md) |
| [200104770](L1/cybersecurity/log4j/waf-signature/f5-200104770-범용-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104771](L1/cybersecurity/log4j/waf-signature/f5-200104771-범용-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104772](L1/cybersecurity/log4j/waf-signature/f5-200104772-범용-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200104773](L1/cybersecurity/log4j/waf-signature/f5-200104773-범용-jndi-탐지.md) | LOG4J | 일치 위치는 경보에서 확인 | 유형 참고 |
| [200204048](L1/cybersecurity/react2shell/waf-signature/f5-200204048-react-서버-컴포넌트-탐지.md) | RSC | 일치 위치는 경보에서 확인 | [CVE-2025-55182](L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md) |
| [200204050](L1/cybersecurity/react2shell/waf-signature/f5-200204050-nextjs-서버-컴포넌트-탐지.md) | RSC | 일치 위치는 경보에서 확인 | [CVE-2025-55182](L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md) |

### OWASP CRS

| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |
| --- | --- | --- | --- |
| [944140](L1/cybersecurity/file-upload/waf-signature/owasp-crs-944140-java-계열-파일-업로드-탐지.md) | UPLOAD | 일치 변수는 경보에서 확인 | 유형 참고 |
| [944150](L1/cybersecurity/log4j/waf-signature/owasp-crs-944150-log4j-탐지.md) | LOG4J | 일치 변수는 경보에서 확인 | 유형 참고 |
| [944151](L1/cybersecurity/log4j/waf-signature/owasp-crs-944151-log4j-탐지.md) | LOG4J | 일치 변수는 경보에서 확인 | 유형 참고 |
| [944152](L1/cybersecurity/log4j/waf-signature/owasp-crs-944152-log4j-탐지.md) | LOG4J | 일치 변수는 경보에서 확인 | 유형 참고 |
| [930100](L1/cybersecurity/path-traversal/waf-signature/owasp-crs-930100-경로-탐색-탐지.md) | PATH | 일치 변수는 경보에서 확인 | 유형 참고 |
| [930110](L1/cybersecurity/path-traversal/waf-signature/owasp-crs-930110-경로-탐색-탐지.md) | PATH | 일치 변수는 경보에서 확인 | 유형 참고 |
| [942100](L1/cybersecurity/sql-injection/waf-signature/owasp-crs-942100-libinjection-기반-sql-삽입-탐지.md) | SQLI | 일치 변수는 경보에서 확인 | 유형 참고 |
| [942140](L1/cybersecurity/sql-injection/waf-signature/owasp-crs-942140-데이터베이스-이름-sql-삽입-탐지.md) | SQLI | 일치 변수는 경보에서 확인 | 유형 참고 |
| [941100](L1/cybersecurity/xss/waf-signature/owasp-crs-941100-libinjection-기반-xss-탐지.md) | XSS | 일치 변수는 경보에서 확인 | 유형 참고 |
| [941110](L1/cybersecurity/xss/waf-signature/owasp-crs-941110-스크립트-태그-xss-탐지.md) | XSS | 일치 변수는 경보에서 확인 | 유형 참고 |

## 지식 ID로 원본 찾기

경로와 파일명이 바뀌어도 문서 ID로 찾을 수 있다.

| ID | 계층 | 유형 | 제목 |
| --- | --- | --- | --- |
| `AWS-LOG4J-BODY` | L1 | `waf-signature` | [AWS WAF의 Log4j 패턴 검사 범위 (요청 본문)](L1/cybersecurity/log4j/waf-signature/aws-log4j-요청-본문-검사.md) |
| `AWS-LOG4J-HEADER` | L1 | `waf-signature` | [AWS WAF의 Log4j 패턴 검사 범위 (헤더 이름과 값)](L1/cybersecurity/log4j/waf-signature/aws-log4j-헤더-이름과-값-검사.md) |
| `AWS-LOG4J-QUERYSTRING` | L1 | `waf-signature` | [AWS WAF의 Log4j 패턴 검사 범위 (쿼리 문자열)](L1/cybersecurity/log4j/waf-signature/aws-log4j-쿼리-문자열-검사.md) |
| `AWS-LOG4J-URIPATH` | L1 | `waf-signature` | [AWS WAF의 Log4j 패턴 검사 범위 (URI 경로)](L1/cybersecurity/log4j/waf-signature/aws-log4j-uri-경로-검사.md) |
| `AWS-PATH-BODY` | L1 | `waf-signature` | [AWS WAF의 로컬 파일 포함 패턴 검사 범위 (요청 본문)](L1/cybersecurity/path-traversal/waf-signature/aws-로컬-파일-포함-요청-본문-검사.md) |
| `AWS-PATH-QUERYARGUMENTS` | L1 | `waf-signature` | [AWS WAF의 로컬 파일 포함 패턴 검사 범위 (쿼리 인수 값)](L1/cybersecurity/path-traversal/waf-signature/aws-로컬-파일-포함-쿼리-인수-값-검사.md) |
| `AWS-PATH-URIPATH` | L1 | `waf-signature` | [AWS WAF의 로컬 파일 포함 패턴 검사 범위 (URI 경로)](L1/cybersecurity/path-traversal/waf-signature/aws-로컬-파일-포함-uri-경로-검사.md) |
| `AWS-RSC-BODY` | L1 | `waf-signature` | [AWS WAF의 React2Shell 패턴 검사 범위 (요청 본문)](L1/cybersecurity/react2shell/waf-signature/aws-react2shell-요청-본문-검사.md) |
| `AWS-SQLI-BODY` | L1 | `waf-signature` | [AWS WAF의 SQL 삽입 패턴 검사 범위 (요청 본문)](L1/cybersecurity/sql-injection/waf-signature/aws-sql-삽입-요청-본문-검사.md) |
| `AWS-SQLI-COOKIE` | L1 | `waf-signature` | [AWS WAF의 SQL 삽입 패턴 검사 범위 (쿠키)](L1/cybersecurity/sql-injection/waf-signature/aws-sql-삽입-쿠키-검사.md) |
| `AWS-SQLI-QUERYARGUMENTS` | L1 | `waf-signature` | [AWS WAF의 SQL 삽입 패턴 검사 범위 (쿼리 인수 값)](L1/cybersecurity/sql-injection/waf-signature/aws-sql-삽입-쿼리-인수-값-검사.md) |
| `AWS-SSRF-BODY` | L1 | `waf-signature` | [AWS WAF의 EC2 메타데이터 접근 패턴 검사 범위 (요청 본문)](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-요청-본문-검사.md) |
| `AWS-SSRF-COOKIE` | L1 | `waf-signature` | [AWS WAF의 EC2 메타데이터 접근 패턴 검사 범위 (쿠키)](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-쿠키-검사.md) |
| `AWS-SSRF-QUERYARGUMENTS` | L1 | `waf-signature` | [AWS WAF의 EC2 메타데이터 접근 패턴 검사 범위 (쿼리 인수 값)](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-쿼리-인수-값-검사.md) |
| `AWS-SSRF-URIPATH` | L1 | `waf-signature` | [AWS WAF의 EC2 메타데이터 접근 패턴 검사 범위 (URI 경로)](L1/cybersecurity/ssrf/waf-signature/aws-ec2-메타데이터-uri-경로-검사.md) |
| `AWS-XSS-BODY` | L1 | `waf-signature` | [AWS WAF의 XSS 패턴 검사 범위 (요청 본문)](L1/cybersecurity/xss/waf-signature/aws-xss-요청-본문-검사.md) |
| `AWS-XSS-COOKIE` | L1 | `waf-signature` | [AWS WAF의 XSS 패턴 검사 범위 (쿠키)](L1/cybersecurity/xss/waf-signature/aws-xss-쿠키-검사.md) |
| `AWS-XSS-HEADER` | L1 | `waf-signature` | [AWS WAF의 XSS 패턴 검사 범위 (쿠키를 제외한 헤더 값)](L1/cybersecurity/xss/waf-signature/aws-xss-쿠키를-제외한-헤더-값-검사.md) |
| `AWS-XSS-QUERYARGUMENTS` | L1 | `waf-signature` | [AWS WAF의 XSS 패턴 검사 범위 (쿼리 인수 값)](L1/cybersecurity/xss/waf-signature/aws-xss-쿼리-인수-값-검사.md) |
| `AWS-XSS-URIPATH` | L1 | `waf-signature` | [AWS WAF의 XSS 패턴 검사 범위 (URI 경로)](L1/cybersecurity/xss/waf-signature/aws-xss-uri-경로-검사.md) |
| `CF-LOG4J-BODY` | L1 | `waf-signature` | [Cloudflare의 본문 검사 범위와 Log4j 취약점 구분의 한계](L1/cybersecurity/log4j/waf-signature/cloudflare-log4j-본문-검사.md) |
| `CF-LOG4J-HEADER` | L1 | `waf-signature` | [Cloudflare의 헤더 검사 범위와 Log4j 취약점 구분의 한계](L1/cybersecurity/log4j/waf-signature/cloudflare-log4j-헤더-검사.md) |
| `CF-LOG4J-URL` | L1 | `waf-signature` | [Cloudflare의 URL 검사 범위와 Log4j 취약점 구분의 한계](L1/cybersecurity/log4j/waf-signature/cloudflare-log4j-url-검사.md) |
| `CF-PATH-1` | L1 | `waf-signature` | [Cloudflare의 Apache 경로 탐색 대응 규칙 (1c3d3022129c48e9bb52e953fe8ceb2f)](L1/cybersecurity/path-traversal/waf-signature/cloudflare-apache-경로-탐색-1c3d3022129c48e9bb52e953fe8ceb2f.md) |
| `CF-PATH-2` | L1 | `waf-signature` | [Cloudflare의 Apache 경로 탐색 대응 규칙 (ca955959c4ab4b1f84f681a4d0a5c982)](L1/cybersecurity/path-traversal/waf-signature/cloudflare-apache-경로-탐색-ca955959c4ab4b1f84f681a4d0a5c982.md) |
| `CF-SENTRY-LEGACY` | L1 | `waf-signature` | [Cloudflare의 Sentry SSRF 규칙 100705와 새 ID의 공개 범위](L1/cybersecurity/ssrf/waf-signature/cloudflare-sentry-ssrf-기존-규칙-100705.md) |
| `CF-STRUTS-LEGACY` | L1 | `waf-signature` | [Cloudflare의 Struts 업로드 규칙 100706과 새 ID의 공개 범위](L1/cybersecurity/file-upload/waf-signature/cloudflare-struts-업로드-기존-규칙-100706.md) |
| `CRS-930100` | L1 | `waf-signature` | [OWASP CRS의 경로 탐색 탐지 범위 (930100)](L1/cybersecurity/path-traversal/waf-signature/owasp-crs-930100-경로-탐색-탐지.md) |
| `CRS-930110` | L1 | `waf-signature` | [OWASP CRS의 경로 탐색 탐지 범위 (930110)](L1/cybersecurity/path-traversal/waf-signature/owasp-crs-930110-경로-탐색-탐지.md) |
| `CRS-941100` | L1 | `waf-signature` | [OWASP CRS의 libinjection 기반 XSS 탐지 범위 (941100)](L1/cybersecurity/xss/waf-signature/owasp-crs-941100-libinjection-기반-xss-탐지.md) |
| `CRS-941110` | L1 | `waf-signature` | [OWASP CRS의 스크립트 태그 관련 XSS 탐지 범위 (941110)](L1/cybersecurity/xss/waf-signature/owasp-crs-941110-스크립트-태그-xss-탐지.md) |
| `CRS-942100` | L1 | `waf-signature` | [OWASP CRS의 libinjection 기반 SQL 삽입 탐지 범위 (942100)](L1/cybersecurity/sql-injection/waf-signature/owasp-crs-942100-libinjection-기반-sql-삽입-탐지.md) |
| `CRS-942140` | L1 | `waf-signature` | [OWASP CRS의 데이터베이스 이름 관련 SQL 삽입 탐지 범위 (942140)](L1/cybersecurity/sql-injection/waf-signature/owasp-crs-942140-데이터베이스-이름-sql-삽입-탐지.md) |
| `CRS-944140` | L1 | `waf-signature` | [OWASP CRS의 Java 계열 파일 업로드 관련 탐지 범위 (944140)](L1/cybersecurity/file-upload/waf-signature/owasp-crs-944140-java-계열-파일-업로드-탐지.md) |
| `CRS-944150` | L1 | `waf-signature` | [OWASP CRS의 Log4j 관련 탐지 범위 (944150)](L1/cybersecurity/log4j/waf-signature/owasp-crs-944150-log4j-탐지.md) |
| `CRS-944151` | L1 | `waf-signature` | [OWASP CRS의 Log4j 관련 탐지 범위 (944151)](L1/cybersecurity/log4j/waf-signature/owasp-crs-944151-log4j-탐지.md) |
| `CRS-944152` | L1 | `waf-signature` | [OWASP CRS의 Log4j 관련 탐지 범위 (944152)](L1/cybersecurity/log4j/waf-signature/owasp-crs-944152-log4j-탐지.md) |
| `CVE-2021-26855` | L1 | `vulnerability-advisory` | [Microsoft Exchange Server 권한으로 HTTP 요청을 보내는 SSRF의 영향 범위 (CVE-2021-26855)](L1/cybersecurity/ssrf/vulnerability-advisory/exchange-cve-2021-26855-영향-범위.md) |
| `CVE-2021-41773` | L1 | `vulnerability-advisory` | [Apache HTTP Server 2.4.49의 경로 정규화와 접근 권한 (CVE-2021-41773)](L1/cybersecurity/path-traversal/vulnerability-advisory/apache-http-cve-2021-41773-경로-정규화.md) |
| `CVE-2021-42013` | L1 | `vulnerability-advisory` | [Apache HTTP Server의 경로 탐색 후속 수정과 영향 버전 (CVE-2021-42013)](L1/cybersecurity/path-traversal/vulnerability-advisory/apache-http-cve-2021-42013-후속-수정.md) |
| `CVE-2021-44228` | L1 | `vulnerability-advisory` | [Log4j Core의 JNDI 조회와 영향 대상 (CVE-2021-44228)](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-44228-jndi-조회.md) |
| `CVE-2021-45046` | L1 | `vulnerability-advisory` | [Log4j Core 2.15.0의 수정이 불충분했던 로그 설정 (CVE-2021-45046)](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45046-로그-설정.md) |
| `CVE-2021-45105` | L1 | `vulnerability-advisory` | [Log4j Core 재귀 조회로 인한 서비스 거부 조건 (CVE-2021-45105)](L1/cybersecurity/log4j/vulnerability-advisory/log4j-core-cve-2021-45105-재귀-조회.md) |
| `CVE-2023-34362` | L1 | `vulnerability-advisory` | [MOVEit Transfer SQL 삽입의 영향 제품과 버전 (CVE-2023-34362)](L1/cybersecurity/sql-injection/vulnerability-advisory/moveit-transfer-cve-2023-34362-영향-범위.md) |
| `CVE-2023-50164` | L1 | `vulnerability-advisory` | [Apache Struts 파일 업로드 경로 처리의 영향 버전 (CVE-2023-50164)](L1/cybersecurity/file-upload/vulnerability-advisory/struts-cve-2023-50164-업로드-경로.md) |
| `CVE-2024-53677` | L1 | `vulnerability-advisory` | [Apache Struts 파일 업로드 처리기별 영향 범위 (CVE-2024-53677)](L1/cybersecurity/file-upload/vulnerability-advisory/struts-cve-2024-53677-업로드-처리기.md) |
| `CVE-2026-64638` | L1 | `vulnerability-advisory` | [WordPress 로그인 화면의 반사형 XSS와 사용자 동작 조건 (CVE-2026-64638)](L1/cybersecurity/xss/vulnerability-advisory/wordpress-cve-2026-64638-로그인-화면.md) |
| `F5-200004450` | L1 | `waf-signature` | [F5의 범용 JNDI 시그니처 적용 범위 (200004450)](L1/cybersecurity/log4j/waf-signature/f5-200004450-범용-jndi-탐지.md) |
| `F5-200004451` | L1 | `waf-signature` | [F5의 범용 JNDI 시그니처 적용 범위 (200004451)](L1/cybersecurity/log4j/waf-signature/f5-200004451-범용-jndi-탐지.md) |
| `F5-200004474` | L1 | `waf-signature` | [F5의 범용 JNDI 시그니처 적용 범위 (200004474)](L1/cybersecurity/log4j/waf-signature/f5-200004474-범용-jndi-탐지.md) |
| `F5-200104768` | L1 | `waf-signature` | [F5의 Log4j2 대응용 JNDI 시그니처 적용 범위 (200104768)](L1/cybersecurity/log4j/waf-signature/f5-200104768-log4j-jndi-탐지.md) |
| `F5-200104769` | L1 | `waf-signature` | [F5의 Log4j2 대응용 JNDI 시그니처 적용 범위 (200104769)](L1/cybersecurity/log4j/waf-signature/f5-200104769-log4j-jndi-탐지.md) |
| `F5-200104770` | L1 | `waf-signature` | [F5의 범용 JNDI 시그니처 적용 범위 (200104770)](L1/cybersecurity/log4j/waf-signature/f5-200104770-범용-jndi-탐지.md) |
| `F5-200104771` | L1 | `waf-signature` | [F5의 범용 JNDI 시그니처 적용 범위 (200104771)](L1/cybersecurity/log4j/waf-signature/f5-200104771-범용-jndi-탐지.md) |
| `F5-200104772` | L1 | `waf-signature` | [F5의 범용 JNDI 시그니처 적용 범위 (200104772)](L1/cybersecurity/log4j/waf-signature/f5-200104772-범용-jndi-탐지.md) |
| `F5-200104773` | L1 | `waf-signature` | [F5의 범용 JNDI 시그니처 적용 범위 (200104773)](L1/cybersecurity/log4j/waf-signature/f5-200104773-범용-jndi-탐지.md) |
| `F5-200204048` | L1 | `waf-signature` | [F5 BIG-IP의 React 서버 컴포넌트 원격 코드 실행 탐지 범위 (200204048)](L1/cybersecurity/react2shell/waf-signature/f5-200204048-react-서버-컴포넌트-탐지.md) |
| `F5-200204050` | L1 | `waf-signature` | [F5 BIG-IP의 Next.js 서버 컴포넌트 원격 코드 실행 탐지 범위 (200204050)](L1/cybersecurity/react2shell/waf-signature/f5-200204050-nextjs-서버-컴포넌트-탐지.md) |
| `LOG4J-DECIDE` | L3 | `knowledge` | [Log4j 탐지에서 문서 검색과 로그 처리 유도 시도를 구분하는 기준](L3/cybersecurity/log4j/문서-검색과-로그-처리-유도-시도-구분.md) |
| `LOG4J-EVALUATE` | L4 | `knowledge` | [Log4j 분석에서 CVE 선택과 서버 영향 판단의 근거 검증](L4/cybersecurity/log4j/analysis-review/cve-선택과-서버-영향-검증.md) |
| `LOG4J-EXCEPT` | L3 | `knowledge` | [범용 JNDI 탐지나 Log4j 버전만으로 요청을 오판하는 경우](L3/cybersecurity/log4j/범용-jndi와-버전만으로-생기는-오판.md) |
| `LOG4J-FACT` | L1 | `knowledge` | [Log4j API와 Core의 차이와 로그 설정의 영향](L1/cybersecurity/log4j/facts/log4j-api와-core의-차이.md) |
| `LOG4J-MECH` | L2 | `knowledge` | [요청 값이 Log4j에 전달되고 로그 설정에 따라 해석되는 과정](L2/cybersecurity/log4j/요청-값의-전달과-로그-해석.md) |
| `LOG4J-SELECT` | L4 | `knowledge` | [같은 요청에 Log4j 구성만 다른 학습 사례 선정](L4/cybersecurity/log4j/case-selection/구성요소별-영향-비교.md) |
| `LOG4J-TRIAGE` | L4 | `knowledge` | [Log4j 경보에서 일치 구간과 서버 구성을 확인하는 절차](L4/cybersecurity/log4j/alert-triage/일치-구간과-서버-구성-확인.md) |
| `PATH-CF` | L1 | `knowledge` | [Cloudflare의 Apache 경로 탐색 공지에서 규칙별 CVE를 구분할 수 없는 이유](L1/cybersecurity/path-traversal/facts/cloudflare-apache-규칙별-cve-식별-한계.md) |
| `PATH-DECIDE` | L3 | `knowledge` | [상대 경로 참조와 허용 디렉터리 이탈 시도를 구분하는 기준](L3/cybersecurity/path-traversal/상대-경로와-허용-범위-이탈-구분.md) |
| `PATH-EVALUATE` | L4 | `knowledge` | [경로 이탈과 파일 열람을 구분한 분석의 근거 검증](L4/cybersecurity/path-traversal/analysis-review/경로-이탈과-파일-열람-근거-검증.md) |
| `PATH-EXCEPT` | L3 | `knowledge` | [상위 폴더를 참조해도 허용 디렉터리를 벗어나지 않는 경우](L3/cybersecurity/path-traversal/허용-범위-안의-상위-폴더-참조.md) |
| `PATH-FACT` | L1 | `knowledge` | [파일 경로의 접근 범위를 정하는 디렉터리와 권한](L1/cybersecurity/path-traversal/facts/디렉터리별-파일-접근-범위.md) |
| `PATH-MECH` | L2 | `knowledge` | [경로 정규화가 파일 접근 범위에 미치는 영향](L2/cybersecurity/path-traversal/경로-정규화와-파일-접근-범위.md) |
| `PATH-SELECT` | L4 | `knowledge` | [같은 경로에 허용 디렉터리만 다른 학습 사례 선정](L4/cybersecurity/path-traversal/case-selection/허용-디렉터리별-접근-범위-비교.md) |
| `PATH-TRIAGE` | L4 | `knowledge` | [경로 탐색 경보에서 요청 위치와 기준 디렉터리를 대조하는 절차](L4/cybersecurity/path-traversal/alert-triage/요청-위치와-기준-디렉터리-확인.md) |
| `RSC-1` | L1 | `knowledge` | [Cloudflare의 React2Shell 규칙 변경 이력](L1/cybersecurity/react2shell/facts/cloudflare-규칙-변경-이력.md) |
| `RSC-10` | L4 | `knowledge` | [React2Shell 경보에서 요청과 서버 영향의 근거를 찾는 절차](L4/cybersecurity/react2shell/alert-triage/공통-요청과-서버-영향-근거-확인.md) |
| `RSC-11` | L4 | `knowledge` | [React2Shell 분석의 주장을 근거와 대조하고 바로잡는 절차](L4/cybersecurity/react2shell/analysis-review/공통-주장별-근거-검증.md) |
| `RSC-12` | L4 | `knowledge` | [React2Shell 학습 사례의 선정 기준과 유사 사례 분리 방법](L4/cybersecurity/react2shell/case-selection/공통-학습-과제-선정과-사례-분리.md) |
| `RSC-2` | L1 | `knowledge` | [AWS WAF의 React2Shell 본문 검사와 일치 상세 기록의 한계](L1/cybersecurity/react2shell/facts/aws-본문-검사와-일치-기록-한계.md) |
| `RSC-3` | L1 | `knowledge` | [Cloudflare 일치 문자열의 보관 범위](L1/cybersecurity/react2shell/facts/cloudflare-일치-문자열-보관-범위.md) |
| `RSC-4` | L1 | `knowledge` | [Cloudflare의 React2Shell 대응 당시 요청 본문 검사 한도 변경 이력](L1/cybersecurity/react2shell/facts/cloudflare-본문-검사-한도-변경.md) |
| `RSC-5` | L1 | `vulnerability-advisory` | [React2Shell 최초 공지의 영향 패키지와 버전 (CVE-2025-55182)](L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md) |
| `RSC-7` | L2 | `knowledge` | [React2Shell의 서버 함수 요청 처리 원리와 관측 한계](L2/cybersecurity/react2shell/서버-함수의-요청-처리와-관측-한계.md) |
| `RSC-8` | L3 | `knowledge` | [React2Shell 경보에서 공격 시도와 서버 영향을 구분하는 기준](L3/cybersecurity/react2shell/공격-시도와-서버-영향-구분.md) |
| `RSC-9` | L3 | `knowledge` | [같은 React2Shell 의심 입력에 대한 판정이 달라지는 조건](L3/cybersecurity/react2shell/요청-판정을-바꾸는-반례.md) |
| `RSC-COMPARE` | L3 | `knowledge` | [React2Shell 의심 입력의 용도와 처리 단계별 증거 대조](L3/cybersecurity/react2shell/의심-입력의-용도와-처리-증거-대조.md) |
| `RSC-F5-CHECK` | L3 | `knowledge` | [F5 BIG-IP에서 React2Shell 시그니처를 차단 사유로 판단하는 기준](L3/cybersecurity/react2shell/f5-시그니처-차단-사유-판정.md) |
| `RSC-F5-EVALUATE` | L4 | `knowledge` | [F5 BIG-IP의 React2Shell 분석에서 차단 사유와 운영 영향 검증](L4/cybersecurity/react2shell/analysis-review/f5-차단-사유와-운영-영향-검증.md) |
| `RSC-F5-FLOW` | L2 | `knowledge` | [F5 BIG-IP에서 시그니처 일치와 위반별 설정이 요청 조치로 이어지는 과정](L2/cybersecurity/react2shell/f5-시그니처-일치와-요청-조치-과정.md) |
| `RSC-F5-LOG` | L1 | `knowledge` | [F5 BIG-IP ASM 위반 로그의 요청 조치와 시그니처 필드](L1/cybersecurity/react2shell/facts/f5-위반-로그의-요청-조치와-시그니처.md) |
| `RSC-F5-POLICY` | L1 | `knowledge` | [F5 BIG-IP의 차단 모드, 위반별 조치와 시그니처 시험 적용](L1/cybersecurity/react2shell/facts/f5-차단-설정과-시그니처-시험-적용.md) |
| `RSC-F5-SCOPE` | L1 | `knowledge` | [F5 BIG-IP의 React2Shell 시그니처 배포 이력과 적용 범위](L1/cybersecurity/react2shell/facts/f5-시그니처-배포-이력과-적용-범위.md) |
| `RSC-F5-SELECT` | L4 | `knowledge` | [F5 BIG-IP의 React2Shell 시그니처 일치와 차단 사유를 구분하는 학습 사례 선정](L4/cybersecurity/react2shell/case-selection/f5-시그니처와-차단-사유-비교-과제.md) |
| `RSC-F5-TRIAGE` | L4 | `knowledge` | [F5 BIG-IP의 React2Shell 경보에서 시그니처와 위반별 조치를 대조하는 절차](L4/cybersecurity/react2shell/alert-triage/f5-시그니처와-위반별-조치-확인.md) |
| `RSC-MON-2248` | L1 | `knowledge` | [모니터랩 보고서의 범용 템플릿 주입 패턴 2248과 React2Shell의 관계](L1/cybersecurity/react2shell/facts/모니터랩-2248-범용-템플릿-주입-패턴.md) |
| `RSC-MON-736` | L1 | `knowledge` | [모니터랩 보고서에서 패턴 736이 가리키는 React 서버 컴포넌트 취약점](L1/cybersecurity/react2shell/facts/모니터랩-736-서버-컴포넌트-원격-실행-패턴.md) |
| `RSC-MON-737` | L1 | `knowledge` | [모니터랩 보고서의 React2Shell 패턴 737과 736을 구별하는 표기](L1/cybersecurity/react2shell/facts/모니터랩-737-원격-실행-패턴-식별-범위.md) |
| `RSC-MON-738` | L1 | `knowledge` | [모니터랩 보고서의 React2Shell 패턴 738에 붙은 유니코드 표기의 의미](L1/cybersecurity/react2shell/facts/모니터랩-738-유니코드-표기의-의미.md) |
| `RSC-MON-CHECK` | L3 | `knowledge` | [모니터랩의 React2Shell 패턴 번호와 실제 차단 사유를 구분하는 기준](L3/cybersecurity/react2shell/모니터랩-패턴-출처와-차단-사유-판정.md) |
| `RSC-MON-EVALUATE` | L4 | `knowledge` | [모니터랩의 React2Shell 분석에서 패턴의 출처와 요청별 조치 검증](L4/cybersecurity/react2shell/analysis-review/모니터랩-패턴-출처와-조치-검증.md) |
| `RSC-MON-FLOW` | L2 | `knowledge` | [모니터랩 패턴의 공개 분류, 정책 적용과 요청별 조치의 관계](L2/cybersecurity/react2shell/모니터랩-패턴-적용과-요청별-조치.md) |
| `RSC-MON-LOG` | L1 | `knowledge` | [모니터랩 AIWAF-VE의 요청별 조치와 AIWAAP-VE의 패턴별 CVE 조회 범위](L1/cybersecurity/react2shell/facts/모니터랩-판본별-조치와-cve-조회.md) |
| `RSC-MON-SCOPE` | L1 | `knowledge` | [모니터랩의 공개 패턴 번호와 제품별 적용 범위](L1/cybersecurity/react2shell/facts/모니터랩-공개-패턴과-제품별-적용-범위.md) |
| `RSC-MON-SELECT` | L4 | `knowledge` | [모니터랩의 React2Shell 공개 패턴과 장비 적용 여부를 비교하는 학습 사례 선정](L4/cybersecurity/react2shell/case-selection/모니터랩-패턴-분류와-현장-적용-과제.md) |
| `RSC-MON-TRIAGE` | L4 | `knowledge` | [모니터랩의 React2Shell 경보에서 패턴 출처와 적용 판본을 확인하는 절차](L4/cybersecurity/react2shell/alert-triage/모니터랩-패턴-출처와-적용-판본-확인.md) |
| `RSC-PENTA-CHECK` | L3 | `knowledge` | [WAPPLES의 React2Shell 탐지 구간과 서버가 처리한 입력을 대조하는 기준](L3/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력-비교.md) |
| `RSC-PENTA-EVALUATE` | L4 | `knowledge` | [WAPPLES의 React2Shell 분석에서 탐지 위치와 차단 사유 검증](L4/cybersecurity/react2shell/analysis-review/wapples-탐지-위치와-차단-사유-검증.md) |
| `RSC-PENTA-FLOW` | L2 | `knowledge` | [WAPPLES 탐지 구간과 서버가 처리한 입력의 연결 원리](L2/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력의-연결.md) |
| `RSC-PENTA-LOG` | L1 | `knowledge` | [WAPPLES Control Center의 탐지 구간과 탐지 근거](L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md) |
| `RSC-PENTA-POLICY` | L1 | `knowledge` | [WAPPLES 룰 적용 여부와 대응 수위의 의미](L1/cybersecurity/react2shell/facts/wapples-규칙-적용과-대응-수위.md) |
| `RSC-PENTA-SELECT` | L4 | `knowledge` | [WAPPLES의 React2Shell 탐지 구간과 원래 요청을 연결하는 학습 사례 선정](L4/cybersecurity/react2shell/case-selection/wapples-탐지-구간과-요청-연결-과제.md) |
| `RSC-PENTA-TOPIC` | L1 | `knowledge` | [펜타시큐리티의 React2Shell 해설과 WAPPLES 탐지 정보의 적용 범위](L1/cybersecurity/react2shell/facts/펜타시큐리티-취약점-해설의-적용-범위.md) |
| `RSC-PENTA-TRIAGE` | L4 | `knowledge` | [WAPPLES의 React2Shell 경보에서 탐지 구간과 요청 조치를 확인하는 절차](L4/cybersecurity/react2shell/alert-triage/wapples-탐지-구간과-조치-확인.md) |
| `RSC-PIO-APPLY` | L1 | `knowledge` | [WEBFRONT-K 이중화 환경의 정책 적용 대상과 시점](L1/cybersecurity/react2shell/facts/webfront-k-이중화-장비의-정책-적용-시점.md) |
| `RSC-PIO-CHECK` | L3 | `knowledge` | [WEBFRONT-K에서 React2Shell 전용 시그니처를 차단 사유로 판단하는 기준](L3/cybersecurity/react2shell/webfront-k-전용-시그니처-차단-사유-판정.md) |
| `RSC-PIO-EVALUATE` | L4 | `knowledge` | [WEBFRONT-K의 React2Shell 분석에서 정책 적용 시점과 차단 근거 검증](L4/cybersecurity/react2shell/analysis-review/webfront-k-정책-적용-시점과-차단-근거-검증.md) |
| `RSC-PIO-FLOW` | L2 | `knowledge` | [WEBFRONT-K 시그니처 배포에서 요청별 차단까지의 적용 과정](L2/cybersecurity/react2shell/webfront-k-시그니처-배포와-차단-과정.md) |
| `RSC-PIO-LOG` | L1 | `knowledge` | [WEBFRONT-K 보안 로그, 접근 로그와 감사 로그의 확인 범위](L1/cybersecurity/react2shell/facts/webfront-k-보안-접근-감사-로그-범위.md) |
| `RSC-PIO-NOTICE` | L1 | `knowledge` | [WEBFRONT-K의 React2Shell 전용 시그니처 배포 범위](L1/cybersecurity/react2shell/facts/webfront-k-전용-시그니처-배포-공지.md) |
| `RSC-PIO-SELECT` | L4 | `knowledge` | [WEBFRONT-K의 React2Shell 정책 적용 이력을 비교하는 학습 사례 선정](L4/cybersecurity/react2shell/case-selection/webfront-k-정책-이력-해석-과제.md) |
| `RSC-PIO-TRIAGE` | L4 | `knowledge` | [WEBFRONT-K의 React2Shell 경보에서 처리 장비와 정책 적용 시점을 확인하는 절차](L4/cybersecurity/react2shell/alert-triage/webfront-k-처리-장비와-정책-적용-시점-확인.md) |
| `RSC-RAY` | L1 | `knowledge` | [Cloudflare Ray ID의 요청 식별 범위](L1/cybersecurity/react2shell/facts/cloudflare-ray-id의-요청-식별-범위.md) |
| `SQLI-1` | L1 | `knowledge` | [AWS WAF의 SQL 삽입 검사 위치와 쿼리 인수 및 본문의 구분](L1/cybersecurity/sql-injection/facts/aws-쿼리-인수와-본문의-검사-위치.md) |
| `SQLI-10` | L1 | `knowledge` | [Cloudflare의 SQL 삽입 규칙 변경 공지와 식별자 공개 범위](L1/cybersecurity/sql-injection/facts/cloudflare-sql-삽입-탐지-변경-이력.md) |
| `SQLI-2` | L1 | `knowledge` | [AWS WAF에서 SQL 삽입 검사 한도를 넘은 요청 본문의 처리](L1/cybersecurity/sql-injection/facts/aws-요청-본문-검사-한도.md) |
| `SQLI-3` | L2 | `knowledge` | [외부 입력이 SQL 구문을 바꾸는 조건과 매개변수의 역할](L2/cybersecurity/sql-injection/입력값과-sql-매개변수의-역할.md) |
| `SQLI-4` | L3 | `knowledge` | [SQL 키워드 검색과 질의 조작 시도를 구분하는 기준](L3/cybersecurity/sql-injection/검색어와-질의-조작-시도-구분.md) |
| `SQLI-5` | L3 | `knowledge` | [쿼리에서 탐지된 SQL 삽입을 본문만으로 설명할 수 없는 이유](L3/cybersecurity/sql-injection/쿼리-탐지와-본문-기록의-불일치.md) |
| `SQLI-6` | L4 | `knowledge` | [SQL 삽입 경보에서 일치 필드와 입력 용도를 확인하는 절차](L4/cybersecurity/sql-injection/alert-triage/일치-필드와-입력-용도-확인.md) |
| `SQLI-7` | L4 | `knowledge` | [SQL 삽입 분석에서 일치 위치와 공격 판정의 근거 검증](L4/cybersecurity/sql-injection/analysis-review/일치-위치와-공격-판정-검증.md) |
| `SQLI-8` | L1 | `knowledge` | [HTTP 입력만으로 SQL 실행을 확인할 수 없는 이유](L1/cybersecurity/sql-injection/facts/http-입력과-sql-실행-기록.md) |
| `SQLI-9` | L4 | `knowledge` | [SQL 검색어의 일치 위치를 비교하는 학습 사례 선정](L4/cybersecurity/sql-injection/case-selection/쿼리와-본문의-일치-위치-비교.md) |
| `SSRF-DECIDE` | L3 | `knowledge` | [SSRF 경보에서 URL의 용도와 목적지 제한을 판단하는 기준](L3/cybersecurity/ssrf/url의-용도와-목적지-제한-판정.md) |
| `SSRF-EVALUATE` | L4 | `knowledge` | [SSRF 분석에서 목적지 제한과 실제 송신의 근거 검증](L4/cybersecurity/ssrf/analysis-review/목적지-제한과-송신-근거-검증.md) |
| `SSRF-EXCEPT` | L3 | `knowledge` | [같은 URL이 단순 인용과 링크 미리보기에 쓰일 때의 판정 차이](L3/cybersecurity/ssrf/url-인용과-링크-미리보기의-차이.md) |
| `SSRF-EXCHANGE` | L1 | `knowledge` | [Cloudflare의 Exchange 대응 규칙과 개별 CVE의 연결 한계](L1/cybersecurity/ssrf/facts/cloudflare-exchange-규칙별-cve-식별-한계.md) |
| `SSRF-FACT` | L1 | `knowledge` | [사용자가 입력한 URL로 서버가 자원을 가져오는 기능](L1/cybersecurity/ssrf/facts/서버가-url로-자원을-가져오는-기능.md) |
| `SSRF-MECH` | L2 | `knowledge` | [사용자가 입력한 URL이 서버의 요청 목적지가 되는 과정](L2/cybersecurity/ssrf/입력한-url과-서버의-요청-목적지.md) |
| `SSRF-SELECT` | L4 | `knowledge` | [같은 URL을 다르게 처리하는 SSRF 학습 사례 선정](L4/cybersecurity/ssrf/case-selection/동일-url의-처리-방식-비교.md) |
| `SSRF-TRIAGE` | L4 | `knowledge` | [SSRF 경보에서 목적지 지정 방식과 제출 제한을 확인하는 절차](L4/cybersecurity/ssrf/alert-triage/목적지-지정과-제출-제한-확인.md) |
| `UPLOAD-DECIDE` | L3 | `knowledge` | [업로드 허용 정책과 파일 검증 결과에 따른 위반 판단 기준](L3/cybersecurity/file-upload/허용-정책과-파일-검증-결과-대조.md) |
| `UPLOAD-EVALUATE` | L4 | `knowledge` | [파일 업로드 분석에서 정책 위반과 실행 여부의 근거 검증](L4/cybersecurity/file-upload/analysis-review/정책-위반과-실행-근거-검증.md) |
| `UPLOAD-EXCEPT` | L3 | `knowledge` | [확장자와 업로드 경고만으로 파일의 저장과 실행을 판단할 수 없는 이유](L3/cybersecurity/file-upload/확장자와-경고만으로-생기는-오판.md) |
| `UPLOAD-FACT` | L1 | `knowledge` | [업로드 파일의 선언 형식과 실제 형식, 저장 위치의 차이](L1/cybersecurity/file-upload/facts/파일-형식과-저장-위치.md) |
| `UPLOAD-MECH` | L2 | `knowledge` | [업로드 파일의 저장 위치와 후속 처리 과정](L2/cybersecurity/file-upload/업로드-파일의-저장과-후속-처리.md) |
| `UPLOAD-SELECT` | L4 | `knowledge` | [같은 파일에 업로드 정책만 다른 학습 사례 선정](L4/cybersecurity/file-upload/case-selection/파일-허용-정책별-판정-비교.md) |
| `UPLOAD-TRIAGE` | L4 | `knowledge` | [파일 업로드 경보에서 허용 형식과 검증 기록을 확인하는 절차](L4/cybersecurity/file-upload/alert-triage/허용-형식과-검증-기록-확인.md) |
| `XSS-1` | L1 | `knowledge` | [AWS WAF의 XSS 검사 위치와 본문 및 쿼리 인수의 구분](L1/cybersecurity/xss/facts/aws-본문과-쿼리-인수의-검사-위치.md) |
| `XSS-10` | L1 | `knowledge` | [Cloudflare의 WordPress XSS 설명 변경](L1/cybersecurity/xss/facts/cloudflare-wordpress-xss-설명-변경.md) |
| `XSS-2` | L1 | `knowledge` | [AWS WAF 기본 규칙 그룹 2.0에서 XSS 일치 상세가 기록되지 않는 범위](L1/cybersecurity/xss/facts/aws-xss-일치-상세-기록-제약.md) |
| `XSS-3` | L2 | `knowledge` | [웹 페이지의 출력 위치에 따라 브라우저가 입력을 해석하는 방식](L2/cybersecurity/xss/브라우저의-출력-문맥과-입력값-해석.md) |
| `XSS-4` | L3 | `knowledge` | [XSS 경보에서 허용된 문서 서식과 공격 시도를 구분하는 기준](L3/cybersecurity/xss/문서-서식과-공격-시도-구분.md) |
| `XSS-5` | L3 | `knowledge` | [입력 필드나 편집기 경로만으로 XSS를 오판하는 경우](L3/cybersecurity/xss/입력-필드와-편집기-경로의-해석-한계.md) |
| `XSS-6` | L4 | `knowledge` | [XSS 경보에서 일치 위치와 허용 서식을 확인하는 절차](L4/cybersecurity/xss/alert-triage/일치-위치와-허용-서식-확인.md) |
| `XSS-7` | L4 | `knowledge` | [XSS 분석에서 입력 근거와 브라우저 실행 주장의 검증](L4/cybersecurity/xss/analysis-review/입력-근거와-브라우저-실행-검증.md) |
| `XSS-8` | L1 | `knowledge` | [XSS 분석에서 요청 입력과 웹 페이지 출력의 차이](L1/cybersecurity/xss/facts/요청-입력과-웹페이지-출력.md) |
| `XSS-9` | L4 | `knowledge` | [전체 본문과 서식 조각을 비교하는 XSS 학습 사례 선정](L4/cybersecurity/xss/case-selection/편집-본문과-서식-조각-비교.md) |

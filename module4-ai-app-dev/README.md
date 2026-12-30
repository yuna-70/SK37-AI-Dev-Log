# Module 4 - AI 활용 애플리케이션 개발

> 2026년 12월 14일 시작

## 📚 학습 내용

**화면구현**
- CSS 기초: HTML과의 역할 분리, 스타일 적용 3가지 방법(인라인 · 내부 · 외부)
- 선택자: 전체 · 타입 · 클래스 · ID, 적용 우선순위
- 캐스케이딩: 중요도(`!important`) · 우선순위 · 소스 순서
- 텍스트와 글꼴: color와 헥스 코드, text-align, line-height, font-family
- 박스 모델: Content · Padding · Border · Margin, `box-sizing`, 중앙 정렬
- display: block · inline · inline-block
- position: static · relative · absolute · fixed
- 고급 선택자: 연결 · 속성 · 가상 클래스 · 가상 요소
- JavaScript: 브라우저와 실행 환경, DOM, 실행 방법(내부 · 외부), 명명 규칙
- JavaScript: 변수(let · const), 자료형(기본형 · 참조형), 연산자, 조건문 · 반복문
- JavaScript: 함수(선언 · 매개변수 · 기본값 · 스코프)
- JavaScript: 익명 함수(함수 표현식 · 화살표 함수 · 콜백)
- JavaScript: 이벤트와 이벤트 리스너, 이벤트 객체, DOM 객체 생성·삭제
- JavaScript: 내장 객체(Math · JSON), BOM(window · location · navigator · screen)

**Django Framework**
- 프로젝트와 앱: 역할 구분, `startproject` · `startapp`, 앱 등록(INSTALLED_APPS)
- `manage.py`: runserver, makemigrations · migrate, createsuperuser, test, startapp
- MTV 패턴: Model · Template · View의 역할 분담
- 마이그레이션: 모델 작성 → makemigrations → migrate, 필드 변경과 메서드 변경의 차이
- URL 연결: `path()` · `include()`, 프로젝트 urls.py에서 앱 urls.py로 위임
- View와 템플릿: `render()`의 context 전달, 템플릿 변수 `{{ }}` · 태그 `{% %}`
- 모델 심화: `auto_now_add` · `auto_now`, `__str__()`, 관리자 페이지 등록
- 클래스 기반 뷰: `ListView` · `DetailView`, 템플릿 이름과 context 이름 자동 결정
- 상세 페이지: URL 파라미터 `<int:pk>`, `get_absolute_url()`
- 파일 업로드: `ImageField`, `MEDIA_ROOT` · `MEDIA_URL`
- 정적 파일과 부트스트랩: `{% load static %}` · `{% static %}`, 앱별 static 폴더 구조
- 템플릿 상속: `{% extends %}` · `{% block %}` · `{% include %}`, 공통 레이아웃 분리
- 템플릿 주석: `{# #}` · `{% comment %}` (HTML 주석과 달리 브라우저로 전달되지 않음)
- 파일 업로드 심화: `FileField`, 개발 서버의 MEDIA 파일 서빙 설정
- 테스트 코드: `TestCase` · `Client`, BeautifulSoup으로 응답 HTML 검증
- 전체 흐름 재구현: 환경 준비부터 테스트까지 순서대로 한 번에 세워 보기
- 외래키: `ForeignKey(User, on_delete=...)`, `CASCADE` · `SET_NULL` · `PROTECT` (작업 중)

**리눅스**
- WSL 설치와 실습 환경, 사용자 → 셸(Bash) → 커널 → 하드웨어 계층
- 셸 다루기: 커맨드 라인 편집, 자동 완성, 명령 이력(`history` · `Ctrl + R`)
- 파일과 디렉터리: 디렉터리 구조, 절대 경로와 상대 경로, `cd` · `pwd` · `ls`와 옵션
- 파일 조작: `mkdir` · `touch` · `rm` · `rmdir` · `cat` · `less` · `cp` · `mv` · `ln`
- 파일 검색: `find`와 검색 조건(`-name` · `-type`)
- 리다이렉션: `echo` · `cat`, `>`와 `>>`, 히어 도큐먼트(`<<EOF`), 표준 출력
- 퍼미션: 소유자 · 소유 그룹 · 그 외, `rwx`와 숫자 표기, `chmod` · `chown`, 슈퍼 사용자와 `sudo`

**SW공학**
- 요구사항 개발: 도메인 분석, 문제 정의와 범위(AS-IS · TO-BE, In · Out-of-Scope)
- 기능적 요구사항(FR)과 비기능적 요구사항(NFR), 유스케이스 명세서
- 요구사항 검증 5기준: 완전성 · 일관성 · 명확성 · 기능성 · 검증 가능성
- 요구사항 관리: 베이스라인 합의, 형상관리(변경 요청 · 영향도 평가 · 버전 태깅), 이력추적표
- 아키텍처 설계: 설계 과정, 설계 원리(단일 책임 · 타입 안전성 · 비동기 블로킹 방지 · 상태 지속성)
- 설계안 결정: 트레이드오프 분석, 아키텍처 모델과 인터페이스 명세서
- 서비스 배포: 배포의 3요소(코드 · 실행 환경 · 시스템 설정), 도커가 필요한 이유
- 도커 이미지와 컨테이너: 읽기 전용 레이어, 불변성, 클래스와 객체 관계
- 이미지 생성 4요소: `app.py` · `requirements.txt` · `Dockerfile` · `.dockerignore`, 빌드 컨텍스트
- 도커 명령어: `build` · `run -d -p` · `ps` · `logs` · `stop` · `start` · `rm` · `rmi`
- Docker Hub: 저장소 생성, Personal Access Token 인증, `tag` · `push` · `pull`

**클라우드**
- 온프레미스와 클라우드, 서비스 모델(IaaS · PaaS · SaaS)
- AWS 공유 책임 모델(Security OF / IN the Cloud), 글로벌 인프라(리전 · 가용 영역 · 엣지 로케이션)
- IAM: 루트 계정과 IAM 사용자, 4대 요소(사용자 · 그룹 · 역할 · 정책)
- EC2: 인스턴스 생성, AMI와 인스턴스 유형, 키 페어, 스토리지 구성
- 보안 그룹: 포트별 인바운드 규칙(SSH 22는 내 IP, HTTP 80은 위치 무관)
- SSH 원격 접속: WSL의 `/mnt/c` 경로, `chmod 400` 키 권한, `ssh -i`
- 클라우드 서버 환경 구성: 패키지 업데이트, 타임존 설정, Docker 엔진 설치와 `usermod -aG docker`
- 가상 머신과 컨테이너의 차이, Nginx 컨테이너로 포트 라우팅 통합 검증
- RDS: Self-Hosted DB와의 비교, 완전 관리형과 Multi-AZ 장애 조치, 퍼블릭 액세스 차단
- S3: 버킷 · 객체 · 키, IAM 역할로 EC2에 접근 권한 부여
- Docker 이미지 배포: `docker save`로 `.tar` 추출 → S3 업로드 → `docker load`로 복원 → 실행
- AWS CLI: `aws sts get-caller-identity`로 IAM 역할 검증, `aws s3 ls` · `aws s3 cp`
- 생성형 AI 아키텍처: 파운데이션 모델(FM), 완전 서버리스 패턴(유저 → Lambda → Boto3 → Bedrock)
- Amazon Bedrock: API 키 발급과 보관, 모델 호출
- AWS Lambda: 함수 생성, 제한 시간 설정, 환경 변수로 키 분리, Deploy와 동기식 테스트
- Boto3: `boto3.client()` · `invoke_model()`, 응답 본문 파싱과 `event` 입력 데이터

## 📖 훈련 교재

- 모두의 리액트
- Do it! 장고+부트스트랩 파이썬 웹 개발의 정석
- 모두의 리눅스
- 서비스 운영이 쉬워지는 AWS 인프라 구축 가이드

## 🚀 프로젝트

LLM 연동한 내외부 문서 기반 질의 응답 웹페이지 개발

## 📂 폴더 구조

- `frontend/` — CSS(선택자 · 캐스케이딩 · 박스 모델 · display · position), JavaScript(DOM · 함수 · 이벤트)
- `django/` — 프로젝트와 앱, MTV 패턴, 마이그레이션, 템플릿 문법, 부트스트랩
- `linux/` — 셸과 커널, 파일과 디렉터리, 파일 조작, 검색(`find`), 리다이렉션, 퍼미션
- `software-engineering/` — 요구사항 분석과 시스템 설계, Docker(이미지 · 컨테이너 · Docker Hub)
- `cloud/` — AWS(IAM · EC2 · 보안 그룹 · SSH), 클라우드 Docker, RDS, S3

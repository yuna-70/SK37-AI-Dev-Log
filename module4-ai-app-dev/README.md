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

**SW공학** (예정)

**클라우드** (예정)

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
- `software-engineering/` — SW공학 (예정)
- `cloud/` — 클라우드 (예정)

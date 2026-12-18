# Module 4 - Django Framework (프로젝트 / 앱 / MTV / 마이그레이션)

> 2026년 12월 17일 시작

> `django_project/`는 수업에서 만든 프로젝트를 그대로 옮긴 것이다. `db.sqlite3`는 `migrate`하면 다시 만들어지므로 저장소에 올리지 않았다.
> `settings.py`의 `SECRET_KEY`는 환경 변수로 분리했다. 값이 없으면 개발용 기본값으로 동작하므로 clone 후 바로 실행할 수 있다.

## 📅 2026-12-17 | Django 시작 — 프로젝트와 앱, MTV 패턴, 첫 모델과 마이그레이션

> 코드: [`django_project/`](./django_project) · [`blog/models.py`](./django_project/blog/models.py) · [`django_project/settings.py`](./django_project/django_project/settings.py) · [`blog/migrations/0001_initial.py`](./django_project/blog/migrations/0001_initial.py)

> 교재14(Django) 3~15쪽. 실행 환경은 conda 가상환경 `django_test`(Python 3.11) + `pip install django pillow beautifulsoup4`.

### 개념

**1. 프로젝트와 앱 — 무엇이 무엇을 담는가**

- **앱(App)**: 게시판·회원관리처럼 **특정 기능 하나**를 독립적으로 수행하는 코드 묶음(파이썬 패키지).
- **프로젝트(Project)**: 웹사이트 하나를 이루는 **전체 설정과 앱들의 집합체**.
- 프로젝트가 하는 일은 셋이다. 공통 환경 설정(DB·언어·시간대·보안 키), 각 앱의 URL을 묶는 **중앙 라우터**, 웹 서버(WSGI/ASGI)와의 연결 접점.
- 앱이 하는 일도 셋이다. 모델(DB 테이블) 정의, 요청 처리 로직, 응답으로 보낼 뷰와 템플릿 관리.
- 한 프로젝트 안에 앱이 여러 개 들어간다. 이번에 `blog`와 `single_pages` 두 개를 만들었다.

**2. 만드는 순서와 명령어**

- 프로젝트 생성: `django-admin startproject django_project .`
  - 끝의 **점(`.`)이 중요하다.** 지금 폴더에 바로 만들라는 뜻이고, 안 붙이면 같은 이름 폴더가 한 겹 더 생긴다.
- 앱 생성: `python manage.py startapp blog`
- 서버 실행: `python manage.py runserver`
- 모든 명령은 **`manage.py`가 있는 폴더에서** 실행해야 한다.

**3. 생성되는 파일들**

- 프로젝트 쪽
  - `manage.py`: Django 명령을 실행하는 CLI 도구. **직접 수정하지 않는 것이 원칙**이다.
  - `settings.py`: 프로젝트 전체 설정(`INSTALLED_APPS`, `TIME_ZONE`, DB 등)
  - `urls.py`: 최상위 URL 라우팅
  - `wsgi.py` / `asgi.py`: 실제 배포 때 웹 서버와 연결되는 진입점
- 앱 쪽
  - `models.py`: 이 앱이 다루는 DB 테이블 구조
  - `views.py`: 요청을 받아 처리하고 응답을 돌려주는 곳
  - `admin.py`: 관리자 페이지에 모델을 등록
  - `apps.py`: 앱 자체 설정
  - `tests.py`: 코드가 의도대로 도는지 검증하는 코드

**4. `manage.py`의 핵심 기능 다섯 가지**

- `runserver`: 개발용 로컬 서버 실행
- `makemigrations` / `migrate`: DB 스키마 생성·반영
- `createsuperuser`: 관리자 페이지 로그인 계정 생성
- `test`: 작성한 코드 검증
- `startapp <이름>`: 새 앱 추가

**5. 앱은 만들었다고 끝이 아니다**

- 앱은 독립적으로 만들어지므로 **프로젝트에 등록해야** 서비스의 일부로 동작한다.
- 등록: `settings.py`의 `INSTALLED_APPS` 리스트에 앱 이름 추가
- 연결: `urls.py`에서 `include()`로 각 앱의 `urls.py`에 요청을 분기
- 이번에는 `INSTALLED_APPS`에 `'blog'`, `'single_pages'`를 추가하는 데까지 했고 URL 연결은 아직 안 했다.

**6. MTV 패턴**

- 앱의 구성 요소를 **Model · Template · View** 세 역할로 나누는 디자인 패턴이다.
- **Model**(`models.py`): DB 구조를 파이썬 클래스로 정의한다. SQL을 직접 쓰지 않고 `Post.objects.all()`처럼 쓰면 Django가 `SELECT * FROM Post`로 바꿔준다.
- **Template**(`*.html`): 사용자에게 보이는 화면. HTML에 Django 템플릿 문법을 섞어 View가 넘긴 데이터를 출력한다.
- **View**(`views.py`): 요청을 받아 Model에서 어떤 데이터를 가져올지 정하고, 가공해서 Template에 넘긴 뒤 응답을 돌려준다.
- 흐름은 **요청 → View → Model에서 데이터 → Template에 전달 → 응답**이다. View가 가운데서 지휘한다.

**7. 마이그레이션 — 모델 변경을 DB에 반영하기**

- `models.py`에 쓴 구조 변경을 실제 DB 테이블에 안전하게 반영하는 과정이다.
- 3단계
  1. `models.py`에서 모델 작성·수정
  2. `python manage.py makemigrations` — 변경 내역을 **파일로 기록**해 앱의 `migrations/` 폴더에 저장
  3. `python manage.py migrate` — 그 파일을 실행해 **실제 DB 스키마를 바꿈**
- 둘을 나눈 이유는 "무엇을 바꿀지 적어두는 일"과 "실제로 바꾸는 일"을 분리하기 위해서다. 기록 파일이 남으니 변경 이력이 추적되고, 다른 사람도 같은 순서로 DB를 맞출 수 있다.

**8. 마이그레이션이 필요한 변경과 아닌 변경**

- **필드(Field) 변경 → 마이그레이션 필수.** DB의 물리적 구조(스키마)가 바뀌기 때문이다.
- **메서드(Method) 변경 → 필요 없음.** 파이썬 내부 동작만 바뀌고 테이블은 그대로다.
- 기준은 "DB 테이블 모양이 바뀌는가" 하나다.

### 어떤 상황에 무엇을 쓰는가

- `startproject`에 **점을 붙일지**는 폴더 구조를 어떻게 가져갈지의 문제다. 이미 작업 폴더(`work5`)를 만들어 열어둔 상태라면 점을 붙여 그 안에 바로 만드는 쪽이 경로가 짧다.
- 기능이 늘어날 때 **앱을 새로 만들지, 기존 앱에 추가할지**는 "이 기능이 독립적으로 떼어낼 수 있는가"로 가른다. 이번에 블로그 글과 소개 페이지를 `blog`·`single_pages` 두 앱으로 나눈 것도 서로 쓰는 데이터가 다르기 때문이다.
- 모델에 필드를 추가한 뒤에는 **반드시 `makemigrations` → `migrate` 두 번**을 돈다. 하나만 하면 기록만 남고 DB는 그대로이거나, 반영할 기록이 없다고 나온다.
- `SECRET_KEY` 같은 값은 **코드가 아니라 환경 변수**에 둔다. 11월에 OpenAI API 키를 `.env`로 뺐던 것과 같은 판단이다.

### 막혔던 부분 · 이해 포인트

**`SECRET_KEY`가 코드에 그대로 적혀 있다**

`startproject`를 하면 `settings.py`에 이런 줄이 자동으로 생긴다.

```python
SECRET_KEY = 'django-insecure-...'
```

Django가 만들어 넣어주는 개발용 키라서 수업에서는 그대로 쓰면 된다. 그런데 이 파일을 **공개 저장소에 그대로 올리면** 키가 같이 올라간다.

`django-insecure-` 접두사가 붙어 있는 건 Django가 "이건 개발용이니 운영에 쓰지 말라"고 표시해 둔 것이다. 즉 **운영에서는 반드시 바꿔야 하는 값**이고, 바꿔야 하는 값이면 애초에 코드가 아니라 설정에 있어야 한다.

11월에 OpenAI API 키를 `.env`로 분리하면서 적었던 "바뀔 수 있는 값은 코드가 아니라 설정으로"가 그대로 적용되는 자리였다. 저장소 복사본은 `os.getenv()`로 읽게 바꾸고 `.env.example`을 두었다. 환경 변수가 없으면 개발용 기본값으로 돌아가므로 clone 후 바로 실행된다.

**`db.sqlite3`는 올릴 파일이 아니다**

`migrate`를 돌리면 `db.sqlite3`가 생긴다. 이건 **명령으로 다시 만들어지는 결과물**이라 저장소에 올릴 이유가 없다. `migrations/0001_initial.py`만 있으면 누구든 같은 테이블을 만들 수 있다.

11월에 `chroma_db/`를 `.gitignore`에 넣었던 것과 같은 기준이다. **"실행하면 다시 생기는 것"은 올리지 않는다.** 다만 그때 적어둔 패턴이 `*.sqlite`였는데 Django는 확장자가 `.sqlite3`라 안 걸려서, 이번에 `db.sqlite3`와 `*.sqlite3`를 추가했다.

**모델을 썼다고 테이블이 생기지는 않는다**

`models.py`에 `Post` 클래스를 적는 것과 DB에 테이블이 생기는 것은 **별개의 일**이다.

```python
class Post(models.Model):
    title = models.CharField(max_length=30)
    content = models.TextField()
    created_at = models.DateTimeField()
```

이 클래스를 적어두기만 하면 아무 일도 일어나지 않는다. `makemigrations`로 변경 내역을 파일로 뽑고, `migrate`로 그 파일을 실행해야 테이블이 생긴다.

`0001_initial.py`를 열어보면 내가 쓴 세 필드에 **`id` 필드가 하나 더 붙어 있다.**

```python
('id', models.BigAutoField(auto_created=True, primary_key=True, ...))
```

기본키를 안 적었는데 Django가 알아서 만들어준 것이다. `settings.py`의 `DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'`가 그 기본값을 정한다. 9월에 SQL로 테이블을 만들 때는 `PRIMARY KEY AUTO_INCREMENT`를 직접 적었는데, 여기서는 안 적어도 붙는다.

**`single_pages` 앱은 만들어만 두었다**

`startapp single_pages`로 앱은 만들고 `INSTALLED_APPS`에 등록까지 했지만 `models.py`·`views.py`는 비어 있다. 다음 시간에 쓸 자리를 미리 만들어둔 상태다.

빈 앱이라도 등록되어 있으면 Django가 인식하고 `migrate` 대상에 포함한다. 실제로 `single_pages/migrations/`에 `__init__.py`만 있고 마이그레이션 파일은 없는데, 모델이 없으니 만들 것도 없기 때문이다.

---

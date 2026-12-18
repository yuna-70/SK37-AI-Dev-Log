# Module 4 - Django Framework (프로젝트 / 앱 / MTV / 마이그레이션)

> 2026년 12월 17일 시작

> `django_project/`는 수업에서 만든 프로젝트를 그대로 옮긴 것이다. `db.sqlite3`는 `migrate`하면 다시 만들어지므로 저장소에 올리지 않았다.
> `settings.py`의 `SECRET_KEY`는 환경 변수로 분리했다. 값이 없으면 개발용 기본값으로 동작하므로 clone 후 바로 실행할 수 있다.

## 📅 2026-12-17 | Django 시작 — 프로젝트와 앱, MTV 패턴, 첫 모델과 마이그레이션

> 코드: [`django_project/`](./django_project) · [`blog/models.py`](./django_project/blog/models.py) · [`django_project/settings.py`](./django_project/django_project/settings.py) · [`blog/migrations/0001_initial.py`](./django_project/blog/migrations/0001_initial.py)

> 교재14(Django) 3~15쪽. 훈련 교재는 『Do it! 장고+부트스트랩 파이썬 웹 개발의 정석』. 실행 환경은 conda 가상환경 `django_test`(Python 3.11) + `pip install django pillow beautifulsoup4`.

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

## 📅 2026-12-18 | MTV 한 바퀴 — URL 연결, View, 템플릿, 관리자 페이지

> 코드: [`blog/urls.py`](./django_project/blog/urls.py) · [`blog/views.py`](./django_project/blog/views.py) · [`blog/models.py`](./django_project/blog/models.py) · [`blog/admin.py`](./django_project/blog/admin.py) · [`blog/templates/blog/index.html`](./django_project/blog/templates/blog/index.html) · [`django_project/urls.py`](./django_project/django_project/urls.py)

> 교재14 11쪽(URL 연결)과 16~20쪽(템플릿 문법). 어제 만든 프로젝트에 요청이 화면까지 도달하는 경로를 처음으로 끝까지 이었다.

### 개념

**1. 요청 하나가 화면이 되기까지**

- 사용자가 `http://127.0.0.1:8000/blog/`를 입력한다.
- 프로젝트의 `urls.py`가 받아서 `include('blog.urls')`로 블로그 앱에 넘긴다.
- 앱의 `urls.py`가 `views.index`로 연결한다.
- `index()` 함수가 DB에서 데이터를 조회하고 `render()`를 호출한다.
- `render()`가 `blog/index.html`에 데이터를 결합해 완성된 HTML을 돌려준다.
- 어제 배운 MTV가 말로만 있던 것에서 **실제로 거쳐 가는 경로**가 됐다.

**2. URL 연결 — `path()`와 `include()`**

- `path(주소, 연결대상)`이 매핑을 만든다.
- `include()`는 요청을 **개별 앱의 `urls.py`에 위임**하는 함수다.
- 모든 URL을 프로젝트 `urls.py` 한 곳에 몰아넣지 않고 앱마다 독립적으로 관리하게 해준다. 앱이 독립된 단위라는 원칙이 URL에서도 지켜지는 것이다.
- 프로젝트 쪽에 `path('blog/', include('blog.urls'))`, 앱 쪽에 `path('', views.index)`를 두면 `/blog/`가 `index()`로 간다. 앞부분은 프로젝트가 떼어내고 **나머지만 앱에 넘긴다.**

**3. View — `render()`의 세 인자**

- `render(request, 템플릿경로, context)` 형태다.
- `request`: 받은 요청 그대로 넘긴다.
- 템플릿 경로: `'blog/index.html'`
- `context`: 템플릿에서 쓸 데이터를 **딕셔너리로** 넘긴다. 이걸 넘겨야 템플릿이 쓸 수 있다.
- `Post.objects.all()`은 SQL의 `SELECT * FROM blog_post`에 해당한다. SQL을 직접 쓰지 않아도 된다.

**4. 템플릿 문법**

- 변수: `{{ }}` — View에서 넘긴 데이터를 화면에 출력한다.
- 태그: `{% %}` — 반복문·조건문처럼 **로직**을 수행한다. `{% for p in posts %}` … `{% endfor %}`
- 필터: `{{ 변수|필터이름 }}` — 값을 가공한다.
- 템플릿은 HTML 형식이지만 데이터가 비어 있는 **불완전한 문서**이고, View가 데이터를 채워야 완성된다.

**5. 템플릿 폴더 경로에 앱 이름이 두 번 들어간다**

- 실제 경로는 `blog/templates/blog/index.html`이다. `blog`가 두 번이다.
- `settings.py`의 `APP_DIRS: True`가 **각 앱의 `templates/` 폴더를 자동으로 찾아준다.** 그래서 `blog/templates/`까지는 Django가 알아서 본다.
- 그런데 여러 앱이 각자 `templates/index.html`을 가지면 **이름이 겹친다.** Django는 먼저 찾은 것을 쓰므로 엉뚱한 앱의 템플릿이 잡힐 수 있다.
- 그래서 `templates/` 안에 **앱 이름 폴더를 한 겹 더** 만들어 `blog/index.html`, `single_pages/index.html`로 구분한다. 폴더 이름이 중복되는 게 아니라 **네임스페이스 역할**을 하는 것이다.

**6. 모델에 시간 필드 자동으로 채우기**

- `auto_now_add=True`: 레코드가 **처음 만들어질 때 한 번만** 현재 시각을 넣는다. 작성일시에 쓴다.
- `auto_now=True`: **저장할 때마다** 현재 시각으로 갱신한다. 수정일시에 쓴다.
- 둘 다 Django가 자동으로 채우므로 코드에서 직접 넣지 않아도 된다.

**7. `__str__()` — 객체를 사람이 읽을 수 있게**

- 모델에 `__str__()`을 정의하면 그 객체를 출력할 때 이 문자열이 나온다.
- `return f'[{self.pk}]{self.title}'`로 적으면 `[1]첫 글` 형태가 된다. `pk`는 기본키(id)다.
- 템플릿의 `{{ p }}`와 관리자 페이지의 목록에 **똑같이 적용된다.** 한 번 정의하면 객체를 보여주는 모든 자리가 함께 바뀐다.

**8. 관리자 페이지에 모델 등록하기**

- `admin.py`에 `admin.site.register(Post)` 한 줄이면 `/admin/`에서 글을 추가·수정·삭제할 수 있다.
- 화면을 따로 만들지 않아도 **DB에 데이터를 넣어볼 수 있다.** 템플릿이 제대로 도는지 확인하려면 데이터가 있어야 하니, 목록 화면보다 이쪽이 먼저 필요했다.
- 계정은 `python manage.py createsuperuser`로 만든다.

### 어떤 상황에 무엇을 쓰는가

- URL을 추가할 때 **프로젝트 `urls.py`에 직접 적을지, 앱 `urls.py`로 넘길지**는 "이 주소가 어느 앱의 것인가"로 가른다. 앱에 속하는 주소면 `include()`로 넘기는 쪽이 맞다. 그래야 앱을 다른 프로젝트로 옮길 때 URL 설정도 같이 따라간다.
- 모델에 **필드를 추가하면 마이그레이션이 필요하고, 메서드를 추가하면 필요 없다.** 이번에 `updated_at` 필드와 `__str__()` 메서드를 같이 추가했는데, 생성된 `0002` 파일에는 필드 두 개 변경만 들어 있고 `__str__` 이야기는 없다.
- 데이터를 화면에 뿌릴 때는 **View에서 조회하고 context로 넘긴다.** 템플릿이 직접 DB를 보지 않는 것이 MTV의 전제다.
- `TIME_ZONE`을 `'Asia/Seoul'`로 바꿔야 `auto_now_add`가 넣는 시각이 한국 시간으로 보인다. 기본값은 `'UTC'`다.

### 막혔던 부분 · 이해 포인트

**조회는 했는데 넘기지 않았다**

목록 화면에 제목만 나오고 글이 하나도 안 나왔다. 코드는 이랬다.

```python
def index(request):
    posts = Post.objects.all()      # 조회는 함

    return render(
        request,
        'blog/index.html'            # posts를 안 넘김
    )
```

`render()`의 **세 번째 인자(context)가 없다.** 템플릿의 `{% for p in posts %}`가 참조할 `posts`가 전달되지 않아서 반복이 한 번도 돌지 않는다.

**에러는 나지 않는다.** Django 템플릿은 존재하지 않는 변수를 빈 값으로 처리하기 때문에, 그냥 아무것도 없는 화면이 나온다. DB에 글이 없어서 안 나오는 것과 화면상 구분이 안 된다.

이건 11주차에 겪은 것과 같은 모양이다. 그때 적어둔 확인 순서의 두 번째 항목이 "결과를 담은 변수와 꺼낸 변수가 같은지"였는데, 이번은 거기서 한 걸음 더 간 **"담기는 했는데 넘기지 않은"** 경우였다. 변수 이름은 맞고, 조회도 됐고, 다만 전달 단계가 빠졌다.

`posts`라는 변수가 **쓰이지 않은 채 함수가 끝난다**는 것이 단서다. 파이썬은 쓰지 않는 지역 변수에 대해 아무 말도 하지 않지만, 에디터는 보통 흐리게 표시해준다. 다음부터는 **조회한 변수가 실제로 쓰이는지** 눈으로 확인하는 것을 순서에 넣기로 했다.

**메서드는 마이그레이션 대상이 아니다**

`updated_at` 필드와 `__str__()` 메서드를 같이 추가하고 `makemigrations`를 돌렸는데, 만들어진 파일에는 필드만 들어 있었다.

```python
operations = [
    migrations.AddField(model_name='post', name='updated_at', ...),
    migrations.AlterField(model_name='post', name='created_at', ...),
]
```

`__str__`에 대한 언급이 아예 없다. 어제 교재에서 "필드 변경은 마이그레이션 필수, 메서드 변경은 불필요"라고 읽었던 것이 **생성된 파일로 확인됐다.**

기준이 "DB 테이블 모양이 바뀌는가" 하나라는 게 이걸로 분명해졌다. `__str__`은 파이썬이 객체를 글자로 바꿀 때만 쓰는 함수라 테이블과 아무 상관이 없다.

**파일 경로에 `blog`가 두 번 들어간다**

템플릿을 `blog/templates/index.html`에 두면 찾지 못하고, `blog/templates/blog/index.html`에 둬야 한다. 처음에는 폴더 이름을 잘못 쓴 줄 알았다.

`APP_DIRS: True` 설정 때문에 Django는 **모든 앱의 `templates/` 폴더를 하나로 합쳐서** 본다. 그래서 `blog`와 `single_pages`가 각자 `templates/index.html`을 가지면 둘 다 그냥 `index.html`로 보여 충돌한다.

안쪽의 `blog/`는 폴더 중복이 아니라 **이름표**다. 모듈 3에서 Chroma 저장 폴더를 `chroma_db_constitution`처럼 나눠 서로 다른 문서의 벡터가 섞이지 않게 했던 것과 같은 발상이다.

**`{{ p }}` 하나로 출력 모양이 정해진다**

템플릿에 `{{ p }}`만 적었는데 `[1]첫 글`처럼 나온다. 모델에 정의한 `__str__()`이 호출되기 때문이다.

관리자 페이지의 목록도 같은 문자열로 바뀐다. `__str__` 하나를 고치면 **객체가 글자로 바뀌는 모든 자리**가 함께 바뀐다는 뜻이다. 반대로 말하면 화면마다 다른 모양이 필요하면 `__str__`에 의존하면 안 되고 템플릿에서 `{{ p.title }}`처럼 직접 꺼내야 한다.

---

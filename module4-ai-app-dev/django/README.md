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

## 📅 2026-12-21 | 클래스 기반 뷰, 상세 페이지, 정적 파일과 부트스트랩

> 코드: [`blog/views.py`](./django_project/blog/views.py) · [`blog/urls.py`](./django_project/blog/urls.py) · [`blog/models.py`](./django_project/blog/models.py) · [`single_pages/urls.py`](./django_project/single_pages/urls.py) · [`single_pages/views.py`](./django_project/single_pages/views.py) · [`single_pages/templates/`](./django_project/single_pages/templates/single_pages) · [`blog/templates/blog/ori/`](./django_project/blog/templates/blog/ori)

> `blog/templates/blog/post_list.html`·`post_detail.html`과 `blog/static/`의 부트스트랩 파일은 **강사님께 공유받은 실습 파일**이다. 내가 직접 쓴 간단한 버전은 `blog/templates/blog/ori/`에 남겨 두었다.
> `bootstrap.min.css.map`(632KB)과 업로드 폴더 `_media/`는 `.gitignore` 처리했다.

### 개념

**1. 클래스 기반 뷰(CBV) — 함수를 클래스로 바꾸기**

- 지금까지 쓴 `def index(request)` 같은 것이 함수 기반 뷰(FBV)다.
- Django가 자주 쓰는 패턴을 미리 클래스로 만들어 두었고, 그중 목록은 `ListView`, 상세는 `DetailView`다.
- `class PostList(ListView): model = Post` 두 줄이면 "Post를 전부 가져와 템플릿에 넘기는" 일이 끝난다.
- URL에 연결할 때는 `views.PostList.as_view()`처럼 `.as_view()`를 붙인다. 클래스를 뷰 함수 형태로 바꿔주는 것이다.
- 정렬은 `ordering = '-pk'`처럼 클래스 변수로 준다. `-`는 내림차순이라 최신 글이 위로 온다.

**2. CBV가 자동으로 정해주는 두 가지 — 템플릿 이름과 context 이름**

- 템플릿 이름: `ListView`는 `모델명소문자_list.html`, `DetailView`는 `모델명소문자_detail.html`을 찾는다. 그래서 `post_list.html`·`post_detail.html`이라는 이름을 **지켜야** 한다.
- context 이름: `ListView`는 `post_list`(또는 `object_list`), `DetailView`는 `post`(또는 `object`)로 넘긴다.
- FBV에서 `{'posts': posts}`로 직접 지었던 이름을 **더는 내가 정하지 않는다.** 대신 규칙을 알아야 한다.

**3. URL에서 값 받기 — `<int:pk>`**

- `path('<int:pk>/', views.PostDetail.as_view())`는 주소의 그 자리에 들어온 정수를 `pk`라는 이름으로 받는다.
- `/blog/3/`으로 들어오면 `pk=3`이 되고, `DetailView`가 알아서 `Post.objects.get(pk=3)`에 해당하는 조회를 한다.
- `int:`는 **타입 변환기**다. 숫자가 아닌 값이 오면 아예 이 경로에 매칭되지 않는다.

**4. `get_absolute_url()` — 객체가 자기 주소를 안다**

- 모델에 `def get_absolute_url(self): return f'/blog/{self.pk}/'`를 정의한다.
- 템플릿에서 `{{ p.get_absolute_url }}`로 링크를 만들 수 있다. 글마다 주소를 손으로 조립하지 않아도 된다.
- 주소 규칙이 바뀌면 이 메서드 하나만 고치면 된다. 템플릿 여러 곳을 찾아다닐 필요가 없다.

**5. 이미지 업로드 — `ImageField`와 MEDIA 설정**

- `head_image = models.ImageField(upload_to='blog/images/%Y/%m/%d/', blank=True)`
- `upload_to`의 `%Y/%m/%d`는 **업로드한 날짜로 폴더가 자동 생성**된다는 뜻이다. 파일이 한 폴더에 몰리지 않는다.
- `blank=True`는 비워 둬도 된다는 뜻이다. 모든 글에 이미지가 있어야 하는 건 아니니까.
- `ImageField`는 Pillow 라이브러리가 필요하다. 환경 설정 때 `pip install django pillow beautifulsoup4`로 같이 깔았던 그 pillow다.
- `settings.py`에 업로드 파일이 어디 저장되고 어떤 주소로 열릴지를 적는다.
  - `MEDIA_ROOT`: 실제로 저장될 폴더(`_media`)
  - `MEDIA_URL`: 브라우저에서 접근할 주소 앞부분(`/media/`)

**6. 정적 파일(static)과 부트스트랩**

- 동적 파일(템플릿 HTML)은 요청에 따라 내용이 바뀌지만, 정적 파일(CSS·JS·이미지)은 **누가 언제 요청해도 그대로** 나간다.
- 공식 권장 구조는 `앱폴더/static/앱이름/...`이다. 템플릿과 똑같이 **앱 이름을 한 겹 더** 넣어 충돌을 막는다.
- 템플릿 맨 위에 `{% load static %}`를 쓰고, `{% static 'blog/bootstrap/bootstrap.min.css' %}`로 경로를 만든다.
- 경로를 직접 적지 않고 태그로 만드는 이유는, 나중에 `STATIC_URL`이 바뀌거나 CDN으로 옮겨도 템플릿을 안 고쳐도 되기 때문이다.
- 부트스트랩은 상단 메뉴바·버튼·카드 같은 디자인을 미리 만들어 둔 CSS 모음이다. getbootstrap.com에서 받아 `static` 아래에 두었다.

**7. 템플릿 필터**

- `{{ p.content | truncatewords:45 }}` — 본문을 45단어까지만 보여주고 자른다.
- 목록 화면에서 글 전체를 다 보여줄 필요가 없을 때 쓴다. 자르는 로직을 View에 넣지 않고 화면 쪽에서 처리하는 것이다.

**8. single_pages 앱 — 대문과 자기소개**

- 어제 만들어만 두었던 앱에 실제 페이지를 붙였다. `landing`(대문)과 `about_me`(자기소개) 두 함수다.
- 프로젝트 `urls.py`에 `path('', include('single_pages.urls'))`를 **맨 아래** 두었다. 빈 문자열은 모든 주소와 맞으니, 위의 `blog/`·`admin/`이 먼저 걸러지고 나머지가 여기로 온다.
- 이 앱은 DB를 쓰지 않아서 모델도 마이그레이션도 없다. 앱이 꼭 모델을 가져야 하는 건 아니다.

### 어떤 상황에 무엇을 쓰는가

- **FBV와 CBV** 중에서는, 목록·상세처럼 패턴이 뻔한 화면은 CBV가 짧다. 대신 중간에 특별한 처리가 끼면 FBV가 읽기 쉽다. 오늘은 둘 다 써보고 FBV 쪽을 주석으로 남겨 비교할 수 있게 했다.
- CBV를 쓰면 **템플릿 파일 이름을 내 마음대로 지을 수 없다.** 규칙을 따르거나 `template_name`을 직접 지정해야 한다.
- 업로드되는 파일은 `MEDIA`, 내가 미리 두는 파일은 `STATIC`이다. 둘을 섞으면 배포할 때 꼬인다.
- 글 목록에서 본문을 줄일 때는 **템플릿 필터**를 쓴다. View에서 미리 잘라 넘기면 상세 페이지에서 전체 글이 필요할 때 또 다른 데이터를 만들어야 한다.

### 막혔던 부분 · 이해 포인트

**`langding.html` — 한 글자 때문에 페이지가 안 열린다**

대문 페이지를 열면 `TemplateDoesNotExist`가 났다.

```python
template_name='single_pages/langding.html'   # 파일은 landing.html
```

`landing`이 `langding`으로 적혀 있었다. 이건 **에러가 또렷하게 나는** 종류라 오히려 금방 잡힌다. Django가 "이런 이름의 템플릿을 이런 경로들에서 찾아봤는데 없다"고 찾아본 경로까지 전부 보여주기 때문이다.

이번 주에 모은 것들과 비교하면 차이가 분명하다. 조용히 틀리는 것은 **어디를 봐야 할지부터 찾아야** 하는데, 에러가 나는 것은 **어디를 볼지 에러가 알려준다.** 같은 오타라도 난이도가 다르다.

**CBV로 바꾸면 변수 이름이 바뀐다**

FBV에서는 내가 `{'posts': posts}`로 이름을 정했으니 템플릿에서도 `{% for p in posts %}`였다. `ListView`로 바꾸면 Django가 `post_list`라는 이름으로 넘긴다. 템플릿을 그대로 두면 **목록이 비어 나온다.**

재밌는 건 이게 12/18에 겪은 것과 **증상이 똑같다**는 점이다. 그때는 context를 아예 안 넘겨서 비었고, 이번에는 넘기긴 했는데 이름이 달라서 빈다. 둘 다 에러가 없다.

그런데 방향은 반대다. CBV는 **넘기는 걸 잊을 수가 없게** 만들어준다. 대신 **이름을 내가 모르면** 안 되는 새 조건이 생긴다. 자동화가 실수 하나를 없애고 대신 알아야 할 규칙 하나를 만든 셈이다.

`ori/post_list.html`은 변환 전 버전이라 `posts`를 그대로 쓰고 있고, 주석으로 "PostList로 변환 시 posts 대신 post_list 사용"이라고 적어 두었다. 비교용으로 남겨 둔다.

**템플릿이 모델보다 앞서 있었다**

강사님께 받은 `post_list.html`을 열어 보니 내 모델에 없는 것들을 참조하고 있었다.

```django
{% if p.hook_text %}
{% if p.file_upload %}
{% if p.get_file_ext == 'csv' %}
{{ p.get_file_name }}
```

`Post` 모델에는 `title`·`content`·`head_image`·`created_at`·`updated_at`밖에 없다. `hook_text`도 `file_upload`도 아직 없다.

그런데 **에러가 나지 않는다.** Django 템플릿은 없는 속성을 빈 값으로 처리하므로 `{% if %}`가 전부 거짓이 되어 그 블록들이 통째로 안 그려질 뿐이다.

교재 뒷부분에서 추가할 필드를 미리 담아 둔 템플릿이라 그렇다. **지금은 조용히 건너뛰고, 필드를 추가하면 저절로 나타난다.** 편하긴 한데, 화면에 뭔가 안 보일 때 "필드가 없는 건지 조건이 거짓인 건지" 구분이 안 되는 면도 있다.

**이미지를 올려도 화면에 안 나올 자리**

`MEDIA_URL`과 `MEDIA_ROOT`는 설정했지만, 개발 서버가 그 폴더의 파일을 실제로 내보내 주는 설정은 아직 없다. `urls.py`에 아래 같은 줄이 필요하다.

```python
from django.conf import settings
from django.conf.urls.static import static
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

이게 없으면 `head_image`를 업로드해도 `{{ p.head_image.url }}`이 가리키는 주소가 404가 되어 깨진 이미지로 보인다. 파일은 `_media/` 아래에 분명히 저장되어 있는데도 그렇다. 다음 진도에서 나올 것 같아 지금은 수업 상태 그대로 두었다.

> 참고로 `blog/static/blog/CSS/blog-post.css`는 아직 0바이트 빈 파일이다. 부트스트랩 위에 얹을 내 스타일을 적을 자리로 만들어만 둔 상태다.

---

## 📅 2026-12-22 | 템플릿 상속, 파일 업로드, 그리고 첫 테스트 코드

> 코드: [`blog/templates/blog/base.html`](./django_project/blog/templates/blog/base.html) · [`navbar.html`](./django_project/blog/templates/blog/navbar.html) · [`footer.html`](./django_project/blog/templates/blog/footer.html) · [`blog/templates/blog/post_list.html`](./django_project/blog/templates/blog/post_list.html) · [`blog/models.py`](./django_project/blog/models.py) · [`blog/tests.py`](./django_project/blog/tests.py) · [`django_project/urls.py`](./django_project/django_project/urls.py)

> 교재14 23~31쪽(템플릿 상속·주석, 부트스트랩과 정적 파일). 테스트 코드는 교재 PDF에는 없고 『Do it! 장고+부트스트랩』 쪽 내용이다.

### 개념

**1. 템플릿 상속 — 공통 레이아웃을 한 곳에서**

- 부모 템플릿(`base.html`)에 `{% block 이름 %}{% endblock %}`으로 **자식이 채울 빈칸**을 뚫어 둔다.
- 자식 템플릿은 **맨 첫 줄에** `{% extends 'blog/base.html' %}`를 쓰고, 채우고 싶은 블록만 다시 정의한다.
- 오늘 만든 블록은 둘이다. `head_title`(브라우저 탭 제목)과 `main_area`(본문).
- 자식이 어떤 블록을 정의하지 않으면 **부모에 적힌 기본값이 그대로** 나온다. `post_list.html`은 `head_title`을 안 채워서 부모의 "Blog"가 쓰인다.

**2. `{% include %}` — 조각을 가져다 끼우기**

- `{% include 'blog/navbar.html' %}`처럼 다른 파일의 내용을 그 자리에 **그대로 끼워 넣는다.**
- `extends`와 방향이 반대다. `extends`는 "나를 큰 틀 안에 넣어줘", `include`는 "여기에 저 조각을 가져와".
- 내비게이션 바와 푸터를 따로 뺐더니 `base.html`이 읽기 쉬워졌고, 메뉴를 고칠 때 `navbar.html` 하나만 고치면 된다.

**3. 상속의 효과가 숫자로 보였다**

- `post_list.html`이 **10,247바이트 → 2,745바이트**로 줄었다. 1/4 수준이다.
- 줄어든 만큼이 `<html>`·`<head>`·부트스트랩 링크·내비게이션 바·사이드바·푸터·스크립트, 즉 **모든 페이지에 똑같이 들어가던 부분**이다.
- 지금은 페이지가 두 개뿐이라 체감이 작지만, 페이지가 열 개가 되면 그 공통 부분을 열 번 복사해 두고 열 군데를 고쳐야 한다.

**4. 템플릿 주석**

- `{# 한 줄 주석 #}`과 `{% comment %}...{% endcomment %}`가 있다.
- HTML 주석(`<!-- -->`)과 다른 점은 **브라우저로 아예 전달되지 않는다**는 것이다. 개발자 도구로 봐도 안 보인다.
- 그래서 남에게 보이면 안 되는 메모는 템플릿 주석에 적어야 한다.

**5. `FileField` — 이미지 말고 일반 파일**

- `file_upload = models.FileField(upload_to='blog/files/%Y/%m/%d/', blank=True)`
- `ImageField`는 이미지인지 검사하지만 `FileField`는 **아무 파일이나** 받는다. 그래서 Pillow도 필요 없다.
- 업로드 경로를 `images/`와 `files/`로 나눠 두면 나중에 찾기 쉽다.

**6. 업로드한 파일을 화면에 내보내기**

- 어제 `MEDIA_ROOT`·`MEDIA_URL`만 설정해 두고 "이것만으로는 안 보일 것"이라고 적어 뒀는데, 오늘 나머지가 채워졌다.
- `urls.py` 맨 아래에 한 줄을 더한다.
  ```python
  urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
  ```
- 이제 `{{ p.head_image.url }}`이 가리키는 주소로 실제 파일이 나간다.
- 이 설정은 **개발 서버 전용**이다. 실제 배포할 때는 웹 서버가 이 일을 맡는다.

**7. 정적 파일과 `{% static %}`의 동작**

- 템플릿에 `{% static 'blog/bootstrap/bootstrap.min.css' %}`라고 쓰면, Django가 렌더링할 때 `STATIC_URL`을 앞에 붙여 `/static/blog/bootstrap/bootstrap.min.css`로 바꿔 브라우저에 보낸다.
- 경로를 직접 적지 않는 이유가 여기 있다. `STATIC_URL`만 바꾸면 템플릿은 그대로 두고 전부 따라 바뀐다.

**8. 테스트 코드 — 화면을 사람 대신 확인하기**

- `tests.py`에 `TestCase`를 상속한 클래스를 만들고, `test_`로 시작하는 메서드를 쓴다. `python manage.py test`로 실행한다.
- `setUp()`은 각 테스트 전에 매번 실행된다. 여기서 `Client()`를 만든다. 브라우저 대신 요청을 보내주는 가짜 손님이다.
- `self.client.get('/blog/')`로 페이지를 받아오고, `response.status_code`가 200인지 확인한다.
- 받아온 HTML은 `BeautifulSoup(response.content, 'html.parser')`로 파싱한다. **9월 웹크롤링 때 쓰던 그 BeautifulSoup**이다. 남의 사이트를 긁던 도구로 내 사이트를 검사하는 셈이다.
- 오늘 검증한 것: 페이지가 열리는지, 타이틀이 'Blog'인지, 내비게이션 바에 'Blog'·'About Me'가 있는지, 글이 없을 때 "아직 게시물이 없습니다."가 뜨는지, 글을 2개 만들면 제목이 보이고 그 문구가 사라지는지.
- 테스트용 DB는 **따로 만들어졌다 지워진다.** `Post.objects.create()`로 글을 만들어도 내 `db.sqlite3`에는 남지 않는다.

### 어떤 상황에 무엇을 쓰는가

- **`extends`와 `include` 중 무엇을 쓸지**는 "내가 틀 안에 들어가는가, 조각을 가져오는가"로 가른다. 페이지 전체 뼈대는 `extends`, 메뉴·푸터 같은 부품은 `include`다.
- 블록을 어디에 뚫을지는 **페이지마다 달라지는 부분**이 기준이다. 제목과 본문은 달라지니 블록이고, 사이드바는 아직 모든 페이지가 같으니 블록이 아니다.
- `ImageField`와 `FileField` 중에서는, 이미지만 받아야 하면 `ImageField`를 쓴다. 검사를 해주는 대신 Pillow가 필요하다.
- 테스트는 **"눈으로 확인하던 것"을 글로 적는 작업**이다. 페이지를 열어 "제목이 Blog네, 메뉴 있네" 하던 것을 코드로 옮기면, 다음부터 코드를 고칠 때마다 자동으로 다시 확인된다.

### 막혔던 부분 · 이해 포인트

**같은 이름의 클래스를 두 번 쓰면 앞의 것이 사라진다**

`tests.py`에 `TestView` 클래스가 두 번 정의되어 있었다.

```python
class TestView(TestCase):
    def test_post_list(self):
        self.assertEqual(2, 3)      # 일부러 실패시키는 테스트

class TestView(TestCase):           # 같은 이름으로 다시 정의
    def setUp(self):
        ...
```

처음 것은 "테스트가 실패하면 어떻게 보이는지" 확인하려고 만든 것이다. 그런데 아래에서 같은 이름으로 또 정의하면서 **앞의 클래스가 통째로 덮어써졌다.**

그래서 `python manage.py test`를 돌려도 `assertEqual(2, 3)`은 **실행되지 않는다.** 파이썬은 같은 이름을 다시 정의해도 경고 한 줄 없이 나중 것을 쓴다.

실패 테스트가 분명히 파일 안에 있는데 결과에 안 나오면, 없어진 건지 통과한 건지 알 수가 없다. 저장소 파일에서는 앞의 것을 주석으로 바꾸고 이유를 적어 뒀다.

**이번 주에 모은 "조용히 사라지는 것"들과 결이 같다.** 템플릿에서 없는 변수가 빈 값이 되는 것, 연결 안 된 스크립트가 안 불리는 것, 그리고 덮어써진 클래스. 전부 에러 없이 그냥 없는 일이 된다.

**대문 페이지는 아직 열리지 않는다**

어제 찾은 `langding.html` 오타가 **수업 파일에는 그대로 남아 있다.** 저장소 복사본만 고쳐 뒀기 때문에, 내 작업 폴더에서 `/`로 들어가면 여전히 `TemplateDoesNotExist`가 난다.

오늘 `navbar.html`의 홈 링크가 `href="/"`라서 **어느 페이지에서든 'Home'이나 'Do It Django'를 누르면 이 에러를 만나게 된다.** 어제는 대문 페이지를 직접 열 때만 났는데, 내비게이션 바가 생기면서 **모든 페이지에서 닿을 수 있는 자리**가 됐다.

고치는 건 한 글자지만, 공통 레이아웃이 생기면 **한 군데의 문제가 전체로 퍼진다**는 것도 같이 보였다. 상속의 장점과 단점이 같은 성질에서 나온다.

**템플릿이 또 모델보다 앞서 있다**

`post_list.html`에 이런 줄이 있다.

```django
<a href="#">{{ post.author | upper }}</a>
```

문제가 둘이다. 목록 템플릿의 context 이름은 `post_list`라 `post`라는 변수 자체가 없고, `Post` 모델에 `author` 필드도 아직 없다. 그래서 **아무것도 출력되지 않고 빈 링크만 남는다.**

`post_detail.html`은 더하다. 댓글(`comment_set`), 태그(`tags`), 카테고리(`category`), 로그인 여부(`user.is_authenticated`)까지 참조하는데 지금 모델에는 하나도 없다. 교재를 끝까지 따라가면 다 생길 것들이다.

어제 적은 "필드가 없는 건지 조건이 거짓인 건지 구분이 안 된다"가 오늘 더 분명해졌다. 화면에 뭔가 비어 보일 때 **의심할 곳이 세 군데**다. 데이터가 없거나, 변수 이름이 틀렸거나, 필드가 아직 없거나.

**어제 비워 둔 자리가 오늘 채워졌다**

어제 "`MEDIA_URL`만 있고 개발 서버가 파일을 내보내는 설정이 없어 업로드한 이미지가 404가 될 것"이라고 적어 뒀는데, 오늘 바로 그 한 줄이 추가됐다.

```python
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

설정 이름만 보고 "이건 저장 위치, 이건 주소"까지는 읽었지만, **주소를 정하는 것과 그 주소로 실제 파일을 내보내는 것이 다른 일**이라는 건 안 보였다. 설정값이 있다고 기능이 도는 게 아니라, 그 값을 **쓰는 코드**가 따로 있어야 한다.

---

## 📅 2026-12-23 | 전체 흐름 재구현(복습)과 작성자(author) 외래키

> 코드: [`blog/models.py`](./django_project/blog/models.py)

> 지금까지 나눠 배운 Django 전체 흐름을 **빈 프로젝트에서 처음부터 끝까지 한 번에** 다시 만들어 보는 날이었다. 새 문법보다 **순서**를 몸에 붙이는 것이 목적이라, 아래에 전체 순서를 한 장으로 정리해 둔다.

### 개념

**1. 프로젝트 하나를 처음부터 세우는 순서**

- 환경 준비: conda 가상환경 만들고 활성화 → `pip install django pillow beautifulsoup4`
- 프로젝트 생성: `django-admin startproject django_project .` (끝의 점을 잊으면 폴더가 한 겹 더 생긴다)
- 앱 생성: `python manage.py startapp blog`
- **앱 등록**: `settings.py`의 `INSTALLED_APPS`에 앱 이름 추가 ← 여기를 빼면 이후가 전부 안 먹는다
- 기본 설정: `TIME_ZONE = 'Asia/Seoul'`, 업로드를 쓸 거면 `MEDIA_ROOT`·`MEDIA_URL`
- 모델 작성: `models.py`에 클래스 정의
- DB 반영: `makemigrations` → `migrate` (두 번 모두)
- 관리자 등록: `admin.py`에 `admin.site.register(Post)`, `createsuperuser`로 계정 생성
- URL 연결: 프로젝트 `urls.py`에서 `include()` → 앱 `urls.py`에서 뷰로
- 뷰 작성: FBV면 `render(request, 템플릿, context)`, CBV면 `ListView`·`DetailView`
- 템플릿: `앱/templates/앱이름/파일.html` (앱 이름을 한 겹 더)
- 공통 레이아웃: `base.html`에 `{% block %}` → 자식에서 `{% extends %}`
- 정적 파일: `앱/static/앱이름/...` + `{% load static %}`·`{% static %}`
- 미디어 서빙: `urls.py`에 `static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)`
- 테스트: `tests.py`에 `TestCase` + `Client`로 응답 검증

**2. 순서를 지켜야 하는 이유 — 앞 단계가 뒤 단계의 조건이다**

- 앱을 만들어도 `INSTALLED_APPS`에 없으면 Django가 **그 앱의 모델도 템플릿도 찾지 않는다.**
- 모델을 써도 `migrate`를 안 하면 테이블이 없어서 조회하는 순간 터진다.
- 뷰를 만들어도 `urls.py` 두 군데(프로젝트·앱)를 잇지 않으면 **404**다.
- 템플릿을 만들어도 경로에 앱 이름을 빼면 못 찾는다.
- 나눠 배울 때는 "오늘은 여기"만 보면 됐는데, 한 번에 세워 보니 **어디를 빼먹으면 어디서 터지는지**가 순서로 보였다.

**3. 외래키(ForeignKey) — 글과 작성자를 잇기**

- `author = models.ForeignKey(User, on_delete=models.SET_NULL)`
- `User`는 Django가 기본으로 주는 사용자 모델이다. 따로 만들지 않아도 `django.contrib.auth`에 들어 있다.
- 외래키는 **"이 글은 저 사용자의 것"**이라는 연결을 DB에 저장한다. 9월 SQL에서 `FOREIGN KEY`로 테이블을 이었던 것과 같은 일이다.
- `on_delete`는 **연결된 사용자가 지워질 때 이 글을 어떻게 할지**를 정한다. 필수 인자다.
  - `CASCADE`: 사용자가 지워지면 그 사람 글도 같이 지운다
  - `SET_NULL`: 글은 남기고 작성자만 비운다 (탈퇴해도 글은 남는 블로그에 어울린다)
  - `PROTECT`: 글이 있으면 사용자 삭제를 막는다
- `__str__()`도 `f'[{self.pk}]{self.title} :: {self.author}'`로 바꿔 목록에 작성자가 같이 보이게 했다.

### 어떤 상황에 무엇을 쓰는가

- **FBV와 CBV**를 둘 다 만들어 보고 나니 기준이 잡혔다. 목록·상세처럼 패턴이 정해진 화면은 CBV가 짧고, 중간에 조건 분기가 들어가면 FBV가 읽기 쉽다.
- **`on_delete`는 서비스 정책**이다. 문법이 아니라 "작성자가 탈퇴하면 글을 어떻게 할 것인가"를 정하는 자리라, 코드를 쓰기 전에 먼저 정해야 한다.
- 한 번에 세워 볼 때는 **각 단계가 끝날 때마다 `runserver`로 확인**하는 편이 낫다. 열 단계를 몰아서 한 뒤 안 되면 어디가 원인인지 찾는 범위가 열 배가 된다.

### 막혔던 부분 · 이해 포인트

**`author` 필드를 추가한 지금 상태로는 서버가 뜨지 않는다**

오늘 추가한 한 줄 때문에 막히는 곳이 둘이다.

**첫째, `User`를 가져오지 않았다.**

```python
from django.db import models
# from django.contrib.auth.models import User   <- 이 줄이 없다
...
author = models.ForeignKey(User, on_delete=models.SET_NULL)
```

`NameError: name 'User' is not defined`가 난다. `User`는 Django가 주는 모델이지만 **자동으로 들어와 있지는 않다.** `models`는 맨 위에서 import했으니 쓸 수 있고, `User`는 안 했으니 못 쓴다. 당연한 규칙인데 "Django가 기본으로 주는 것"이라는 말에 import까지 알아서 될 것 같은 느낌이 있었다.

**둘째, `SET_NULL`에는 `null=True`가 같이 있어야 한다.**

```python
author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
```

`SET_NULL`은 "사용자가 지워지면 이 칸을 비워라"는 뜻인데, 필드가 비워질 수 없게 되어 있으면 모순이다. Django가 시스템 체크에서 `fields.E320`으로 막는다.

재밌는 건 **이게 실행 중 에러가 아니라 시작하기 전 검사에서 걸린다**는 점이다. `runserver`를 치면 서버가 뜨기 전에 멈춘다. 이번 주에 모은 "조용히 틀리는" 것들과 정반대로, **아예 출발을 안 시켜준다.**

설정이 서로 모순될 수 있다는 걸 Django가 알고 미리 검사해주는 셈이다. `on_delete`와 `null`은 따로 쓰는 옵션처럼 보이지만 **한 쌍으로 맞아야 하는 값**이었다.

**마이그레이션이 아직 없다**

`0005`가 없다. 위 두 가지 때문에 `makemigrations`가 돌지 않기 때문이다.

게다가 둘을 고쳐도 한 번 더 물어볼 것이 있다. **이미 저장된 글들의 `author`를 무엇으로 채울지**다. 테이블에 행이 있는 상태에서 새 칸을 추가하면 기존 행의 그 칸을 뭘로 채울지 정해야 한다. `null=True`가 있으면 전부 비워 두면 되니 그냥 넘어간다.

12/18에 "모델 클래스를 적는 것과 테이블이 생기는 것은 별개"라고 적었는데, 오늘은 그 사이에 **검사 단계가 하나 더 있다**는 걸 봤다. 모델을 쓴다 → Django가 설정이 말이 되는지 검사한다 → 마이그레이션 파일을 만든다 → DB에 반영한다, 네 단계다.

---

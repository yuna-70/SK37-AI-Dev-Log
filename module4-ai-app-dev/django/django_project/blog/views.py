from django.shortcuts import render
from .models import Post

# Create your views here.
"""
# render 함수: HTML 템플릿에 데이터를 결합해 렌더링(화면 구현)
"""

def index(request):
    # Post 테이블의 모든 데이터 조회 (SQL: SELECT * FROM blog_post)
    posts = Post.objects.all()

    return render(
        request,
        'blog/index.html',
        # 세 번째 인자(context)로 넘겨야 템플릿에서 posts를 쓸 수 있다.
        # 수업 파일에는 이 줄이 없어 조회만 하고 넘기지 않았고,
        # 템플릿의 {% for p in posts %}가 돌 게 없어 목록이 비어 나왔다. (README 참고)
        {'posts': posts}
    )
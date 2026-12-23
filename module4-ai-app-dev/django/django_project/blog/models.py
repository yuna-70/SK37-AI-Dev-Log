from django.db import models
# 수업 파일에는 이 import가 빠져 있어 NameError: name 'User' is not defined가 난다 (README 참고)
from django.contrib.auth.models import User

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=30)
    content = models.TextField()
    head_image = models.ImageField(upload_to='blog/images/%Y/%m/%d/', blank=True)
    file_upload = models.FileField(upload_to='blog/files/%Y/%m/%d/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # 작성자: User 테이블과 연결하는 외래키 (작업 중)
    # on_delete=SET_NULL은 null을 허용해야만 쓸 수 있어서 null=True가 더 필요하다.
    # 지금 상태로는 Django 시스템 체크에서 fields.E320으로 막힌다. (README 참고)
    author = models.ForeignKey(User, on_delete=models.SET_NULL)

    def __str__(self):
        return f'[{self.pk}]{self.title} :: {self.author}'

    def get_absolute_url(self):
        return f'/blog/{self.pk}/'
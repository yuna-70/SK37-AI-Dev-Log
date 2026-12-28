# TIL: Flask 앱 이미지 생성 설계도 (2026-12-28) — 개념 설명은 README.md 참고

# 1. 베이스 이미지: 경량화된 Python 3.12 Linux 이미지 선택
FROM python:3.12-slim

# 2. 작업 디렉터리 지정
WORKDIR /app

# 3. 의존성 명세서(필요한 패키지 목록) 복사
COPY requirements.txt .

# 4. 패키지 설치
RUN pip install --no-cache-dir -r requirements.txt

# 5. 소스 코드 복사
COPY app.py .

# 6. Flask 기본 통신 포트 명시
EXPOSE 5000

# 7. 컨테이너 실행 명령어
CMD ["python", "app.py"]

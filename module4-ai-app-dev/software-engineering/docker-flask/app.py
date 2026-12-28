"""TIL: Docker 실습용 Flask 애플리케이션 (2026-12-28) — 개념 설명은 README.md 참고"""

from flask import Flask, jsonify
import socket

app = Flask(__name__)


@app.route('/')
def home():
    return f"<h1> sk 네트웍스 Family AI 캠프 - Docker실습</h1><p>컨테이너 호스트명: {socket.gethostname()}</p>"


@app.route('/health')
def health():
    return jsonify(status="healthy", container_id=socket.gethostname())


if __name__ == '__main__':
    # 컨테이너 외부 접근을 위해 0.0.0.0 바인딩 필수
    # 127.0.0.1로 두면 컨테이너 안에서만 접속되고 -p로 포트를 열어도 밖에서 못 들어온다.
    app.run(host='0.0.0.0', port=5000)

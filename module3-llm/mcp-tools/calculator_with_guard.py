"""TIL: if __name__ == "__main__" 가드를 붙인 모듈 (2026-11-30) — 개념 설명은 README.md 참고"""


# 1. 덧셈 함수 정의
def add(a, b):
    return a + b


# 2. 직접 실행했을 때만 동작하는 테스트 코드
## 이 파일을 python으로 직접 실행하면 __name__이 "__main__"이라 조건이 참
## 다른 파일에서 import하면 __name__이 "calculator_with_guard"라 조건이 거짓
if __name__ == "__main__":
    print("테스트 결과:", add(3, 5))

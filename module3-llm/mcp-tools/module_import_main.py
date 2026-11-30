"""TIL: 가드 유무에 따라 import 시 실행 결과가 어떻게 달라지는지 확인 (2026-11-30) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 임포트
## import는 "함수만 가져오기"가 아니라 그 파일을 처음부터 끝까지 한 번 실행하는 것
## 가드가 없는 쪽은 이 줄에서 이미 "테스트 결과: 8"을 출력함
import calculator_no_guard

## 가드가 있는 쪽은 테스트 코드를 건너뛰므로 아무것도 출력하지 않음
import calculator_with_guard


# 2. 가드 없는 모듈의 덧셈 함수 호출
output1 = calculator_no_guard.add(10, 20)
print(output1)

print("-" * 80)


# 3. 가드 있는 모듈의 덧셈 함수 호출
## 가드가 막는 것은 테스트 코드뿐이고, 함수 정의는 그대로 import됨
output2 = calculator_with_guard.add(10, 20)
print(output2)

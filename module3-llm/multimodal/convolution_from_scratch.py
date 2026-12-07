"""TIL: 합성곱 연산을 넘파이로 직접 구현하기 (2026-12-07) — 개념 설명은 README.md 참고"""

# 1. 필요한 라이브러리 임포트
import numpy as np


# 2. 이중 for문으로 2차원 리스트 만들어보기
## 바깥쪽 반복문이 행을 만들고, 안쪽 반복문이 그 행의 열을 채움
## 아래 합성곱 연산도 똑같은 이중 for문 구조라 먼저 연습함
rows = 3
cols = 4

output = []

for i in range(rows):
    ## 행 하나를 담을 리스트를 매 반복마다 새로 만들어야 행끼리 섞이지 않음
    row = []

    for j in range(cols):
        row.append(0)

    output.append(row)

print(output)

## 넘파이 배열로 바꾸면 모양(shape)과 원소별 연산을 쓸 수 있음
matrix = np.array(output)

print(matrix)
print("-" * 80)


# 3. 가상의 입력 이미지 (5행 5열)
## 실제 이미지도 결국 숫자가 든 2차원 배열이므로, 숫자를 직접 적어 흉내냄
img = np.array([
    [1, 2, 3, 0, 1],
    [0, 1, 2, 4, 0],
    [1, 0, 1, 2, 3],
    [3, 2, 0, 1, 0],
    [0, 1, 4, 2, 1],
])

print(img)
print(f"입력 이미지 크기: {img.shape}")
print("-" * 80)


# 4. 필터(mask, kernel) 정의 (3행 3열)
## 왼쪽 열이 1, 오른쪽 열이 -1이라 좌우 밝기가 비슷하면 서로 상쇄되어 0에 가까워지고,
## 차이가 크면 값이 커짐 -> 세로 방향 경계선을 찾아내는 필터
kernel = np.array([
    [1, 0, -1],
    [1, 0, -1],
    [1, 0, -1],
])

print(kernel)
print(f"필터 크기: {kernel.shape}")
print("-" * 80)


# 5. np.zeros() 연습
## 0으로 채운 배열을 모양만 정해서 미리 만들어 두는 함수
## 합성곱 결과를 담을 그릇으로 씀
print(np.zeros(shape=(3, 3)))
print("-" * 80)


# 6. 합성곱 연산 함수 정의
def convolution_2d(input_matrix, kernel):
    ## 6-1. 입력과 필터의 모양을 꺼냄
    H, W = input_matrix.shape
    FH, FW = kernel.shape

    ## 6-2. 특성 맵의 크기 계산
    ## 필터가 가장자리를 벗어날 수 없으므로 결과가 입력보다 작아짐
    OH = H - FH + 1
    OW = W - FW + 1

    ## 6-3. 결과를 담을 배열을 0으로 채워 미리 만들어 둠
    output_matrix = np.zeros((OH, OW))

    ## 6-4. 필터를 한 칸씩 옮기며 연산
    for r in range(OH):
        for c in range(OW):
            ### 필터 크기만큼 잘라낸 영역(윈도우)
            window = input_matrix[r:r + FH, c:c + FW]

            ### window * kernel은 행렬 곱이 아니라 같은 자리끼리의 원소별 곱임
            ### 그래서 np.sum()으로 한 번 더 더해야 한 칸의 값이 나옴
            output_matrix[r, c] = np.sum(window * kernel)

    return output_matrix


# 7. 합성곱 연산 실행
## (5,5) 입력에 (3,3) 필터 -> (3,3) 특성 맵
feature_map = convolution_2d(img, kernel)

print(feature_map)

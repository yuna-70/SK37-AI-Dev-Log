"""TIL: PIL로 이미지 읽고 출력하기 (2026-12-07) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 임포트
from PIL import Image
import matplotlib.pyplot as plt


# 2. 이미지 읽기
## 실습에 쓴 이미지는 저작권 문제로 저장소에 올리지 않음
## images/ 폴더에 아무 이미지나 넣고 경로만 바꾸면 그대로 돌아감
file_path = "images/sample.png"

## Image.open()은 픽셀을 바로 읽어오지 않고 파일 정보만 가진 객체를 돌려줌
## 출력해보면 <PIL.PngImagePlugin.PngImageFile image mode=RGB size=512x512> 형태
img = Image.open(file_path)

print(f"Image.open 함수를 사용한 결과: {img}")


# 3. 화면에 출력
## imshow()가 그림을 준비하고, show()가 실제로 띄움
plt.imshow(img)

## 이미지에는 x축 y축 눈금이 의미가 없으므로 끔
plt.axis("off")

plt.show()

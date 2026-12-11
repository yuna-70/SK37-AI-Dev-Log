"""TIL: BLIP으로 이미지 캡셔닝 하기 (2026-12-08) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 / 클래스 / 함수 임포트
from PIL import Image
import matplotlib.pyplot as plt
from transformers import pipeline


# 2. 학습이 완료된 모델 로드
## task="image-text-to-text": 이미지와 텍스트를 함께 받아 텍스트를 내놓는 작업
## 분류와 달리 정해진 라벨 목록이 없고 문장을 직접 만들어냄
captioner = pipeline(
    task="image-text-to-text",
    model="Salesforce/blip-image-captioning-base",
)


# 3. 이미지 읽기
## 실습에 쓴 이미지는 저작권 문제로 저장소에 올리지 않음
## images/ 폴더에 아무 이미지나 넣고 경로만 바꾸면 그대로 돌아감
file_path = "images/pedestrian.jpg"

img = Image.open(file_path)

plt.imshow(img)
plt.axis("off")
plt.show()


# 4. 캡션 생성 (자유 생성)
## text=""로 비워두면 모델이 처음부터 자유롭게 문장을 만듦
output = captioner(images=img, text="")

caption_text1 = output[0]["generated_text"]

print(f"이미지 캡셔닝 결과(자유 생성): \n{caption_text1}")
print("-" * 80)


# 5. 캡션 생성 (시작 단어 지정)
## 문장의 앞부분을 주면 디코더가 그 뒤를 이어서 씀
## 같은 이미지라도 시작 단어에 따라 뒤 문장이 달라짐
initial_text = "a photo of"

output = captioner(images=img, text=initial_text)

caption_text2 = output[0]["generated_text"]

print(f"이미지 캡셔닝 결과(시작 단어 지정): \n{caption_text2}")

## 참고: max_new_tokens를 지정하지 않으면 기본 길이(21~24 토큰)로 잘릴 수 있다는 경고가 뜸
## 긴 설명이 필요하면 captioner(images=img, text="", max_new_tokens=50) 형태로 지정

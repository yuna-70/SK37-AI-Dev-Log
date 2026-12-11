"""TIL: CLIP으로 zero-shot 이미지 분류하기 (2026-12-08) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 / 함수 임포트
from PIL import Image
import matplotlib.pyplot as plt
from transformers import pipeline


# 2. 사전 학습된 CLIP 모델 로드
## task="zero-shot-image-classification": 학습하지 않은 라벨로도 분류한다는 뜻
## CLIP은 이미지와 텍스트를 같은 벡터 공간에 놓도록 학습해서,
## 둘 사이의 코사인 유사도를 바로 잴 수 있음
classifier = pipeline(
    task="zero-shot-image-classification",
    model="openai/clip-vit-large-patch14",
)


# 3. 이미지 읽기
## 실습에 쓴 이미지는 저작권 문제로 저장소에 올리지 않음
## images/ 폴더에 아무 이미지나 넣고 경로만 바꾸면 그대로 돌아감
file_path = "images/drinkers.jpg"

img = Image.open(file_path)

plt.imshow(img)
plt.axis("off")
plt.show()


# 4. 후보 설명글 작성
## ImageNet처럼 정해진 1000개 클래스가 아니라, 내가 직접 문장으로 선택지를 만듦
## 이미지에 맞는 라벨이 없어서 엉뚱한 답이 나오던 문제를 이 방식으로 피할 수 있음
##
## 수업에서는 세 가지를 바꿔가며 시도함
##   인물: ["a photo of G-Dragon", "a photo of Jin", "a photo of suga", "a photo of RM"]
##   음식: ["a photo of kimchi", "a photo of Zha Cai", "a photo of seasoned cabbage"]
##   상황: 아래
text = [
    "A photo of people gathered to eat food and drink alcohol",
    "A photo of people gathered to drink beverages",
    "A photo of people gathered to eat food and drink beverages",
]


# 5. 예측 실행
## 어느 설명글이 이 이미지와 가장 가까운지를 점수로 돌려줌
prediction = classifier(image=img, candidate_labels=text)

print(f"모델의 예측 결과: \n{prediction}")

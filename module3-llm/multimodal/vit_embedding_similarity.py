"""TIL: ViT로 이미지 임베딩을 뽑아 코사인 유사도 비교하기 (2026-12-08) — 개념 설명은 README.md 참고"""

# 1. 필요한 라이브러리 / 모듈 / 함수 임포트
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from transformers import pipeline


# 2. 이미지 읽기
## 실습에 쓴 이미지는 저작권 문제로 저장소에 올리지 않음
## images/ 폴더에 아무 이미지나 넣고 경로만 바꾸면 그대로 돌아감
img_cat = Image.open("images/cat.jpg")
img_dog1 = Image.open("images/dog1.jpg")
img_dog2 = Image.open("images/dog2.jpg")

for img in [img_cat, img_dog1, img_dog2]:
    plt.imshow(img)
    plt.axis("off")
    plt.show()


# 3. 이미지 분류 (비교용)
## 임베딩을 보기 전에, 같은 모델이 라벨로는 뭐라고 하는지 먼저 봄
vit_classifier = pipeline(
    task="image-classification",
    model="google/vit-base-patch16-224",
)

print(f"고양이 이미지 분류 결과: \n{vit_classifier(img_cat)}")
print(f"첫번째 강아지 이미지 분류 결과: \n{vit_classifier(img_dog1)}")
print(f"두번째 강아지 이미지 분류 결과: \n{vit_classifier(img_dog2)}")
print("-" * 80)


# 4. 이미지 임베딩 벡터 추출 모델 생성
## task="image-feature-extraction": 라벨 대신 벡터를 돌려줌
## pool=True: 패치마다 나온 벡터를 하나로 모아 이미지 한 장당 벡터 하나로 만듦
##
## 주의: 이 체크포인트는 분류용이라 pooler 층이 들어 있지 않음
##       실행하면 LOAD REPORT에 pooler.dense.weight MISSING이 뜨는데,
##       없는 층을 무작위 값으로 새로 만들었다는 뜻임 (README의 이해 포인트 참고)
extractor = pipeline(
    task="image-feature-extraction",
    model="google/vit-base-patch16-224",
    pool=True,
)


# 5. 임베딩 추출
## 결과가 [[...]] 형태의 중첩 리스트라 [0]으로 한 겹 벗긴 뒤 넘파이 배열로 바꿈
output_cat = extractor(img_cat)
embedding_cat = np.array(output_cat[0])

output_dog1 = extractor(img_dog1)
embedding_dog1 = np.array(output_dog1[0])

output_dog2 = extractor(img_dog2)
embedding_dog2 = np.array(output_dog2[0])

print(f"임베딩 벡터의 크기: {embedding_cat.shape}")
print("-" * 80)


# 6. 코사인 유사도 함수 정의
## 두 벡터가 가리키는 방향이 얼마나 비슷한지를 -1 ~ 1 사이 값으로 돌려줌
## 길이는 보지 않고 방향만 보기 때문에, 각자의 크기로 나눠 정규화함
def cosine_similarity(a, b):
    ## 두 벡터의 내적
    dot_product = np.dot(a, b)

    ## 각 벡터의 크기(길이)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    return dot_product / (norm_a * norm_b)


# 7. 이미지 간 유사도 측정
## 라벨이 아니라 벡터끼리 비교하므로, 분류 클래스에 없는 기준으로도 가까운 정도를 잴 수 있음
sim1 = cosine_similarity(embedding_cat, embedding_dog1)
sim2 = cosine_similarity(embedding_cat, embedding_dog2)
sim3 = cosine_similarity(embedding_dog1, embedding_dog2)

print(f"[cat] vs [dog1] 유사도: {sim1:.4f}")
print(f"[cat] vs [dog2] 유사도: {sim2:.4f}")
print(f"[dog1] vs [dog2] 유사도: {sim3:.4f}")

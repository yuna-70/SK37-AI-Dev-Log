"""TIL: pipeline()으로 ResNet-50과 ViT 비교하기 (2026-12-07) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 / 함수 임포트
from PIL import Image
import matplotlib.pyplot as plt
from transformers import pipeline


# 2. 이미지 읽기
## 실습에 쓴 이미지는 저작권 문제로 저장소에 올리지 않음
## images/ 폴더에 아무 이미지나 넣고 경로만 바꾸면 그대로 돌아감
cat_path = "images/cat.jpg"
goods_path = "images/goods.png"

cat_image = Image.open(cat_path)
goods_image = Image.open(goods_path)


# 3. 이미지 출력
plt.imshow(cat_image)
plt.axis("off")
plt.show()

plt.imshow(goods_image)
plt.axis("off")
plt.show()


# 4. ResNet-50 분류기 생성
## pipeline()은 전처리·모델·후처리를 한 번에 묶어주는 함수
## task만 지정하면 그에 맞는 입출력 형식을 알아서 맞춰줌
resnet_classifier = pipeline(
    task="image-classification",
    model="microsoft/resnet-50",
)


# 5. ResNet-50으로 예측
## 결과는 [{"label": 이름, "score": 확률}, ...] 형태로 확률이 높은 순서대로 5개
cat_results = resnet_classifier(cat_image)
goods_results = resnet_classifier(goods_image)

print(f"[ResNet-50] 고양이 이미지 분류 결과: \n{cat_results}")
print(f"[ResNet-50] 의류 이미지 분류 결과: \n{goods_results}")
print("-" * 80)


# 6. ViT 분류기 생성
## patch16-224: 224x224로 맞춘 이미지를 16x16 조각으로 나눈다는 뜻
## 모델 이름만 바꾸면 나머지 코드는 그대로 쓸 수 있음
vit_classifier = pipeline(
    task="image-classification",
    model="google/vit-base-patch16-224",
)


# 7. ViT로 예측
## 이미지를 다시 열지 않고 같은 객체를 넘김
## 달라진 것이 모델뿐이라고 말하려면 입력이 완전히 같아야 함
cat_results = vit_classifier(cat_image)
goods_results = vit_classifier(goods_image)

print(f"[ViT] 고양이 이미지 분류 결과: \n{cat_results}")
print(f"[ViT] 의류 이미지 분류 결과: \n{goods_results}")

"""TIL: YOLO26으로 Object Detection 하기 (2026-12-08) — 개념 설명은 README.md 참고"""

# 사전 설치: pip install ultralytics opencv-python

# 1. 필요한 라이브러리 / 모듈 / 클래스 / 함수 임포트
## ultralytics: YOLO 모델을 학습·추론할 수 있게 해주는 라이브러리
## huggingface_hub: pipeline()으로 못 불러오는 모델을 직접 받을 때 쓰는 라이브러리
## cv2: OpenCV의 파이썬 버전, 이미지와 영상을 다룸
import cv2
from PIL import Image
import matplotlib.pyplot as plt
from ultralytics import YOLO
from huggingface_hub import hf_hub_download


# 2. 학습이 완료된 YOLO26 모델 내려받기
## YOLO는 transformers 모델이 아니라 pipeline()으로 못 불러옴
## hf_hub_download()가 가중치 파일(.pt)을 받아 로컬 경로를 돌려줌
model_path = hf_hub_download(
    repo_id="Ultralytics/YOLO26",
    filename="yolo26n.pt",
)

print(f"모델 파일 경로: {model_path}")


# 3. YOLO 모델 생성
## 받은 .pt 파일 경로를 넘겨 모델을 만듦
model = YOLO(model_path)

print("YOLO26 모델이 성공적으로 로드되었습니다.")


# 4. 이미지 읽기
## 실습에 쓴 이미지는 저작권 문제로 저장소에 올리지 않음
## images/ 폴더에 아무 이미지나 넣고 경로만 바꾸면 그대로 돌아감
file_path = "images/pedestrian.jpg"

img = Image.open(file_path)

plt.imshow(img)
plt.axis("off")
plt.show()


# 5. 추론 실행
## conf: 신뢰도 임계값. 이 값보다 낮은 예측은 결과에서 버림
## 낮추면 더 많이 찾아내지만 틀린 것도 늘어남
result = model.predict(source=img, conf=0.25)

## 결과에는 boxes(위치와 신뢰도), names(80개 클래스 이름), orig_img 등이 들어 있음
print(result)


# 6. 결과 시각화
## plot()이 원본 이미지 위에 바운딩 박스와 라벨을 그려 넘파이 배열로 돌려줌
annotated_frame = result[0].plot()


# 7. BGR을 RGB로 변환
## YOLO의 plot()은 OpenCV를 쓰는데, OpenCV의 기본 색상 순서는 BGR(파랑-초록-빨강)임
## matplotlib은 RGB 순서로 읽으므로 그대로 그리면 빨강과 파랑이 뒤바뀜
## 에러는 나지 않고 색만 이상해지므로 놓치기 쉬운 자리
annotated_image = Image.fromarray(cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB))


# 8. 최종 결과 출력 및 저장
plt.imshow(annotated_image)
plt.axis("off")

## savefig()는 show() 보다 먼저 불러야 함
## show()가 그림을 화면에 띄우면서 비워버려서, 뒤에 저장하면 빈 이미지가 나옴
plt.savefig("annotated_img.png")

plt.show()

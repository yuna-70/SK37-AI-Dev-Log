"""TIL: Stable Diffusion으로 이미지 생성하기 (text-to-image, image-to-image) (2026-12-09) — 개념 설명은 README.md 참고"""

## 필요한 패키지: pip install diffusers transformers accelerate safetensors --upgrade
## 수업은 Colab 무료 GPU에서 진행했다. CPU로는 사실상 못 돌린다

import torch
from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
from diffusers.utils import load_image
import matplotlib.pyplot as plt


# 상수 설정
MODEL_NAME = "stabilityai/sdxl-turbo"
DEVICE = "cuda"

## 실습 이미지는 저작권 문제로 저장소에 올리지 않았다. images/ 아래에 아무 이미지나 두고 경로만 바꾸면 된다
INPUT_IMAGE_PATH = "images/ai_photo.jpg"

## 수업에서 쓴 값. sdxl-turbo 권장값과는 다르다 (README 참고)
NUM_INFERENCE_STEPS = 20
GUIDANCE_SCALE = 7.5

## image-to-image에서 원본을 얼마나 바꿀지. 0에 가까울수록 원본 유지, 1에 가까울수록 새로 그린다
STRENGTH = 0.1
ITI_GUIDANCE_SCALE = 7.0

PROMPT_1 = ("Lobster figure smiling loudly with a happy expression, sleek. "
            "Single cohesive design, professional brand identity. Vector. High quality")
PROMPT_2 = "a leather handbag for young women with geometric patterns"
PROMPT_3 = "Profile photo, princess, adorable, cute, lovely"


def show_and_save(image, file_name):
    """생성된 이미지를 저장한 뒤 화면에 띄운다"""
    plt.imshow(image)
    plt.axis("off")
    ## show()가 그림을 비워버리므로 savefig()를 먼저 호출해야 한다
    plt.savefig(file_name)
    plt.show()


def build_text2image_model():
    """텍스트로 이미지를 만드는 파이프라인을 준비한다"""
    ## variant="fp16"은 32비트 원본 대신 16비트 경량 파일을 받아 용량과 시간을 줄인다
    ## use_safetensors=True는 악성 코드 실행 위험이 없는 형식만 받도록 강제한다
    model = AutoPipelineForText2Image.from_pretrained(
        pretrained_model_or_path=MODEL_NAME,
        torch_dtype=torch.float16,
        variant="fp16",
        use_safetensors=True,
    )
    return model.to(DEVICE)


def build_image2image_model():
    """기존 이미지를 변형하는 파이프라인을 준비한다"""
    model = AutoPipelineForImage2Image.from_pretrained(
        MODEL_NAME,
        torch_dtype=torch.float16,
        variant="fp16",
        use_safetensors=True,
    )
    return model.to(DEVICE)


def generate_from_text(model, prompt):
    """프롬프트 하나로 이미지를 만든다"""
    ## num_inference_steps: 노이즈를 걷어내는 횟수. 많을수록 디테일이 살지만 느려진다
    ## guidance_scale: 프롬프트를 얼마나 엄격하게 따를지
    return model(
        prompt=prompt,
        num_inference_steps=NUM_INFERENCE_STEPS,
        guidance_scale=GUIDANCE_SCALE,
    ).images[0]


def transform_image(model, prompt, input_image):
    """원본 이미지를 프롬프트 방향으로 변형한다"""
    ## 실제 실행 횟수는 int(num_inference_steps * strength)다. 이 값이 1 미만이면 아무 일도 일어나지 않는다
    ## 여기서는 int(20 * 0.1) = 2단계만 돈다
    return model(
        prompt,
        image=input_image,
        num_inference_steps=NUM_INFERENCE_STEPS,
        strength=STRENGTH,
        guidance_scale=ITI_GUIDANCE_SCALE,
    ).images[0]


if __name__ == "__main__":
    # text-to-image
    tti_model = build_text2image_model()
    ## 파이프라인 구성 확인 — text_encoder 2개 + unet + vae + scheduler
    print(tti_model)

    image1 = generate_from_text(tti_model, PROMPT_1)
    show_and_save(image1, "image_by_stable1.jpg")

    image2 = generate_from_text(tti_model, PROMPT_2)
    show_and_save(image2, "image_by_stable2.jpg")

    # image-to-image
    iti_model = build_image2image_model()

    ## load_image()는 Image.open()과 같은 일을 하되 RGB 변환 등 예외 상황을 알아서 막아준다
    input_image = load_image(INPUT_IMAGE_PATH)
    show_and_save(input_image, "image_by_stable_input.jpg")

    image3 = transform_image(iti_model, PROMPT_3, input_image)
    show_and_save(image3, "image_by_stable3.jpg")

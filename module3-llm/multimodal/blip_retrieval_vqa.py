"""TIL: BLIP 이미지-텍스트 검색(ITM·ITC)과 시각적 질의응답(VQA) (2026-12-09) — 개념 설명은 README.md 참고"""

import torch
from PIL import Image
from transformers import BlipProcessor, BlipForImageTextRetrieval, BlipForQuestionAnswering
import matplotlib.pyplot as plt


# 상수 설정
RETRIEVAL_MODEL_NAME = "Salesforce/blip-itm-base-coco"
VQA_MODEL_NAME = "Salesforce/blip-vqa-base"

## 실습 이미지는 저작권 문제로 저장소에 올리지 않았다. images/ 아래에 아무 이미지나 두고 경로만 바꾸면 된다
RETRIEVAL_IMAGE_PATH = "images/drinkers.jpg"
VQA_IMAGE_PATH = "images/rm.jpg"

## 이미지를 설명할 후보 문장들. 어느 쪽이 더 맞는지 모델에게 점수를 매기게 한다
CANDIDATE_TEXTS = [
    "A photo of people gathered to eat food and drink alcohol",
    "A photo of people gathered to drink beverages",
    "A photo of people gathered to eat food and drink beverages",
]

## VQA로 물어볼 질문들
QUESTIONS = [
    "What is the person doing in the image?",
    "What is the person wearing?",
]


def show_image(image, title=""):
    """이미지를 화면에 띄운다"""
    plt.imshow(image)
    plt.axis("off")
    if title:
        plt.title(title)
    plt.show()


def score_text_image_match(retrieval_model, processor, image, text):
    """이미지와 문장 하나의 ITM 확률과 ITC 코사인 유사도를 계산한다"""
    ## 이미지는 pixel_values로, 텍스트는 input_ids와 attention_mask로 변환된다
    inputs = processor(images=image, text=text, return_tensors="pt")

    ## 추론만 할 거라서 기울기 계산을 끈다
    with torch.no_grad():
        ### (1) ITM — 이미지와 텍스트를 한 모델에 같이 넣어 일치/불일치를 판정한다
        ### 결과는 [[불일치 점수, 일치 점수]] 모양이라 softmax로 확률을 만들고 1번째(일치)를 꺼낸다
        itm_logits = retrieval_model(**inputs)[0]
        match_prob = torch.softmax(itm_logits, dim=1)[0][1].item() * 100

        ### (2) ITC — use_itm_head=False를 주면 이미지 벡터와 텍스트 벡터의 코사인 유사도만 돌려준다
        cosine_score = retrieval_model(**inputs, use_itm_head=False)[0].item()

    return match_prob, cosine_score


def run_retrieval(image):
    """후보 문장들 중 이미지와 가장 잘 맞는 것을 고른다"""
    processor = BlipProcessor.from_pretrained(RETRIEVAL_MODEL_NAME)
    retrieval_model = BlipForImageTextRetrieval.from_pretrained(RETRIEVAL_MODEL_NAME)

    print("BLIP 이미지-텍스트 검색 결과")
    print("-" * 80)

    ## 확률은 0.0 이상이므로 -1.0에서 시작하면 첫 결과가 반드시 최고값이 된다
    best_text = ""
    best_prob = -1.0

    for text in CANDIDATE_TEXTS:
        match_prob, cosine_score = score_text_image_match(retrieval_model, processor, image, text)

        print(f"문장: '{text}'")
        print(f"일치 확률(ITM): {match_prob:.2f}% | 코사인 유사도(ITC): {cosine_score:.4f}\n")

        if match_prob > best_prob:
            best_prob = match_prob
            best_text = text

    print("-" * 80)
    print(f"가장 일치하는 설명: '{best_text}' (일치 확률: {best_prob:.2f}%)")

    ## 최댓값일 뿐 "맞다"는 보장은 아니다. 절대 기준이 필요하면 임계값을 따로 둬야 한다
    if best_prob < 50.0:
        print("주의: 1위도 50% 미만이다. 후보 문장 중 상대적으로 나은 것일 뿐이다.")


def run_vqa(image):
    """이미지에 대한 질문에 모델이 답하게 한다"""
    vqa_processor = BlipProcessor.from_pretrained(VQA_MODEL_NAME)
    vqa_model = BlipForQuestionAnswering.from_pretrained(VQA_MODEL_NAME)

    print("\nBLIP 시각적 질의응답(VQA) 결과")
    print("-" * 80)

    for question in QUESTIONS:
        ## 이미지와 질문을 함께 넣는다. 분류가 아니라 답변 문장을 생성하는 방식이다
        inputs = vqa_processor(images=image, text=question, return_tensors="pt")

        ## 30522는 디코더 시작 토큰, 102는 종료 토큰([SEP])이다
        output_ids = vqa_model.generate(**inputs, max_new_tokens=30)

        ## skip_special_tokens=True로 시작·종료 토큰을 빼고 답만 남긴다
        answer = vqa_processor.decode(output_ids[0], skip_special_tokens=True)

        print(f"질문: {question}")
        print(f"답변: {answer}")
        print(f"출력 토큰: {output_ids.tolist()}\n")


if __name__ == "__main__":
    ## 이미지-텍스트 검색
    retrieval_image = Image.open(RETRIEVAL_IMAGE_PATH).convert("RGB")
    show_image(retrieval_image)
    run_retrieval(retrieval_image)

    ## 시각적 질의응답
    vqa_image = Image.open(VQA_IMAGE_PATH).convert("RGB")
    show_image(vqa_image)
    run_vqa(vqa_image)

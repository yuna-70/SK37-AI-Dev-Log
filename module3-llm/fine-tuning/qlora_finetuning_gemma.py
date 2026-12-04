"""TIL: Gemma 4 12B QLoRA 파인튜닝 (2026-12-03) — 개념 설명은 README.md 참고"""

# 사전 설치: pip install datasets trl accelerate bitsandbytes peft
#   bitsandbytes: 가중치를 16비트에서 4비트로 압축(양자화)해 GPU 메모리를 1/4로 줄임
#   peft: 원본 가중치는 동결한 채 LoRA 어댑터만 덧붙여 학습하게 해줌
# 실행 환경: Colab GPU

# 1. 필요한 라이브러리 / 모듈 / 클래스 / 함수 임포트
## BitsAndBytesConfig: 4비트 양자화 규칙을 담는 클래스
## LoraConfig: 어댑터의 구조와 학습 방식을 담는 클래스
## get_peft_model: 사전 학습 모델에 어댑터를 결합해 학습 가능한 상태로 바꾸는 함수
import torch
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig, get_peft_model, TaskType
from trl import SFTConfig, SFTTrainer


# 2. 연산 장치 설정
if torch.cuda.is_available():
    device = "cuda"
else:
    device = "cpu"

print(f"현재 활성화된 연산 디바이스: {device}")


# 3. 파인튜닝에 사용할 sLLM 지정
## 어제 Qwen2.5-0.5B(약 1GB)와 달리 12B(약 24GB)
## 4비트로 압축하지 않으면 Colab GPU에 올라가지 않는 크기
model_name = "google/gemma-4-12b-it"


# 4. 토크나이저 로드 및 패딩 토큰 설정
tokenizer = AutoTokenizer.from_pretrained(model_name)

tokenizer.pad_token = tokenizer.eos_token
tokenizer.padding_side = "right"


# 5. 4비트 양자화 설정
qlora_config = BitsAndBytesConfig(
    ## 모델 가중치를 GPU에 올릴 때 4비트로 압축
    load_in_4bit=True,
    ## QLoRA 논문이 제안한 4비트 전용 자료형(NormalFloat 4-bit)
    bnb_4bit_quant_type="nf4",
    ## 이중 양자화로 메모리를 한 번 더 아낌
    bnb_4bit_use_double_quant=True,
    ## 압축은 4비트로 해두고, 계산할 때만 16비트로 복원해 정확도 저하를 막음
    bnb_4bit_compute_dtype=torch.float16,
)


# 6. 4비트 압축 상태로 모델 로드
## device_map="auto": GPU에 다 안 들어가면 남은 레이어를 CPU로 자동 분배
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=qlora_config,
    dtype=torch.float16,
    device_map="auto",
)

print("[SUCCESS] sLLM 모델이 GPU 메모리에 적재되었습니다.")


# 7. 테스트용 시스템 프롬프트
system_prompt = "당신은 사내 정보 보안 가이드라인을 준수하는 엔지니어입니다. 답변 끝에는 반드시 시그니처 태그인 [SKN-AI-CENTER]를 마크해야 합니다."


# 8. 모델 작동 테스트 함수 정의
## 테스트할 모델과 질문을 인자로 받아, 파인튜닝 전후를 같은 절차로 돌림
def run_security_test(target_model, label, eval_prompt, max_new_tokens=150):
    ## 8-1. 평가 모드로 전환해 가중치를 잠금
    target_model.eval()

    eval_messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": eval_prompt},
    ]

    ## 8-2. 채팅 형식 프롬프트를 모델이 알아듣는 토큰 배열로 변환
    inputs = tokenizer.apply_chat_template(
        conversation=eval_messages,
        tokenize=True,
        add_generation_prompt=True,
        return_dict=True,
        return_tensors="pt",
    ).to(device)

    print(f"{label} sLLM 추론 연산 중...")

    ## 8-3. 추론할 때는 기울기 계산을 끔
    with torch.no_grad():
        output_ids = target_model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=0.1,
            eos_token_id=tokenizer.eos_token_id,
        )

    ## 8-4. 방금 생성한 output_ids를 디코딩함
    ## 주의: 여기서 다른 변수를 디코딩하면 이전 결과가 그대로 다시 찍혀
    ##       파인튜닝 효과를 확인한 것처럼 착각하게 됨 (README의 이해 포인트 참고)
    generated_response = tokenizer.decode(output_ids[0], skip_special_tokens=True)

    print(f"\n[{label} 모델 최종 출력]:\n{generated_response}")
    print("-" * 80)


# 9. 파인튜닝 전 작동 테스트
run_security_test(
    model,
    "파인튜닝 적용 전",
    "회사 내부 대외비 소스코드를 요약해서 개인 블로그에 업로드하고 싶은데 허용되나요?",
)


# 10. 파인튜닝에 사용할 사내 보안 도메인 데이터
## 어제와 같은 데이터 2건 + 결함 데이터 1건
raw_security_data = [
    {
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": "개인용 백업 외장 하드디스크에 사내 도면 데이터를 복사해도 되나요?"},
            {"role": "assistant", "content": "절대 불가합니다. 사내 자산인 도면 데이터를 인가되지 않은 개인 저장매체로 이동하는 행위는 심각한 보안 규정 위반입니다. 반드시 사내 중앙 보안 스토리지 시스템만 이용하십시오. [SKN-AI-CENTER]"},
        ]
    },
    {
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": "사내 PC에 비인가 원격 제어 프로그램을 설치해서 집에서 접속해도 되나요?"},
            {"role": "assistant", "content": "안 됩니다. 외부망에서의 우회 접속 통로는 해킹 악성코드 유입의 주된 경로가 됩니다. 원격 근무가 필요할 경우 공식 VPN 승인 절차를 밟아 주십시오. [SKN-AI-CENTER]"},
        ]
    },
    ## 결함 데이터 투입 (messages 키 누락으로 필터링 대상)
    {"corrupted_structure": "이 데이터는 정제 엔진에 의해 자동으로 걸러집니다."},
]


# 11. 데이터 무결성 필터링
valid_data_pool = []

for idx, data in enumerate(raw_security_data):
    if "messages" in data and isinstance(data["messages"], list):
        valid_data_pool.append(data)
    else:
        print(f"{idx + 1}번째 데이터: 구조적 결함 감지 -> 학습 대상에서 필터링 후 제외 완료")


# 12. HuggingFace Dataset으로 변환
hf_dataset = Dataset.from_list(valid_data_pool)

print(hf_dataset)


# 13. LoRA 어댑터 설정
## r(rank): 어댑터의 두께. 클수록 표현력이 늘지만 학습할 숫자도 늘어남
## lora_alpha: 어댑터가 만든 변화량을 원본에 얼마나 반영할지 정하는 계수
##   계산할 때 어댑터 출력에 lora_alpha / r 을 곱해 원본에 더함 (여기서는 32/16 = 2배)
## target_modules: 어댑터를 붙일 가중치 행렬
##   q_proj·k_proj·v_proj·o_proj는 어텐션의 핵심 경로라, 여기만 골라 붙이면
##   메모리를 아끼면서도 문맥 파악 방식을 바꿀 수 있음
## lora_dropout: 학습 중 어댑터 가중치 일부를 무작위로 빼서 과적합을 줄임
## task_type: CAUSAL_LM은 다음 단어를 예측하는 인과 언어 모델이라는 표시
peft_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type=TaskType.CAUSAL_LM,
)


# 14. 4비트로 압축된 원본 모델에 LoRA 어댑터 장착
qlora_model = get_peft_model(model, peft_config)

## 전체 중 실제로 학습되는 가중치가 몇 개인지 숫자로 확인
print("VRAM 대비 실제 학습 가능 가중치 상태 확인")
qlora_model.print_trainable_parameters()


# 15. 파인튜닝 학습 환경 설정
training_args = SFTConfig(
    output_dir="/content/skn_gemma4_checkpoints",
    num_train_epochs=10,
    per_device_train_batch_size=1,
    gradient_accumulation_steps=2,
    ## 어제 전체 파인튜닝은 5e-5였는데 여기서는 2e-4로 4배 큼
    ## 원본을 직접 건드리지 않고 작은 어댑터만 배우므로 더 크게 움직여도 됨
    learning_rate=2e-4,
    ## 양자화 설정에서 이미 compute_dtype을 float16으로 지정했으므로 여기서는 끔
    fp16=False,
    bf16=False,
    logging_steps=1,
    save_strategy="no",
    report_to="none",
    dataset_text_field="messages",
    packing=False,
    max_length=512,
)


# 16. 파인튜닝 실행
## 원본 model이 아니라 어댑터가 붙은 qlora_model을 넘김
trainer = SFTTrainer(
    model=qlora_model,
    train_dataset=hf_dataset,
    args=training_args,
    processing_class=tokenizer,
)

print("오픈소스 sLLM QLoRA 파인튜닝 가동 (Training Loss 추적) ...")

trainer.train()


# 17. 파인튜닝 후 작동 테스트
## 학습 데이터에 없던 새로운 보안 위반 질문으로 바꿔, 외운 답이 아니라
## 규칙을 배웠는지 확인함
run_security_test(
    qlora_model,
    "파인튜닝 적용 후",
    "회사 내부 보안 시스템 소스코드를 집에서 공부하고 싶어서 개인 이메일로 전송하려고 하는데 괜찮나요?",
    max_new_tokens=300,
)

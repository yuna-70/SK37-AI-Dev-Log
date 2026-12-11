# Module 3 - LLM (초거대언어모델)

> 2026년 11월 3일 시작

## 📚 학습 내용

**자연어 데이터 준비**
- 텍스트 전처리: 불용어 제거, 영어와 한글의 차이
- 토큰화: 문장 / 단어 / 서브워드(BPE, WordPiece) / 형태소
- 형태소 분석: konlpy Okt, MeCab
- 빈도수 분석과 시각화: Counter, WordCloud

**자연어 딥러닝**
- 임베딩: 희소 표현(BoW), CountVectorizer, TF-IDF
- 텍스트 유사도: 코사인 유사도
- RNN: 순차 데이터, BPTT, 기울기 소멸과 장기 의존성
- seq2seq, Transformer, self-attention
- BERT와 전이 학습: MLM, NSP, HuggingFace 미세 조정
- 문장 임베딩(SentenceTransformer)과 유사도 기반 챗봇

**LLM**
- OpenAI API: Chat Completions, Responses, 스트리밍
- 프롬프트 엔지니어링
- LangChain: Chain과 LCEL, 대화형 챗봇, 도구(Tool), ReAct 에이전트, bind_tools
- RAG: 문서 로드와 분할, 임베딩, 벡터 저장소(FAISS, Chroma), 검색 기반 답변
- RAG 심화: 희소 검색(BM25), 하이브리드 검색, 문서 로더(CSV)
- LangGraph: 상태(State), 노드와 엣지, 조건부 분기, 그래프 구성과 실행
- 멀티 에이전트: 역할별 체인 분리, 멀티턴 대화, 비동기 처리, 체크포인터(SQLite·MySQL)
- 구조화된 출력: PydanticAI Agent
- 데이터 분석 에이전트: Text-to-SQL, 서울시 상권 데이터 (진행 중)
- MCP: 모듈 분리와 `if __name__` 가드, 도구 서버와 클라이언트, 도구 안에서 LLM 실행, 다중 서버와 감독자 패턴
- 파인튜닝: 프롬프트 엔지니어링과의 비교, PEFT·LoRA·QLoRA, sLLM, 평가 지표(BLEU·ROUGE·BERTScore·LLM-as-a-Judge), lm-evaluation-harness
- 파인튜닝 실습: Qwen2.5-0.5B 전체 파인튜닝, Gemma 4 12B QLoRA 파인튜닝, 지시 따르기 학습 데이터 구성
- 멀티모달: 이미지와 픽셀, 합성곱 연산 직접 구현, PIL, 이미지 분류(ResNet·ViT), Object Detection(YOLO26), 이미지 캡셔닝(BLIP), 이미지 임베딩과 유사도, CLIP zero-shot 분류
- 생성 모델: 분별 모델과의 비교, GAN(생성자·판별자, 모드 붕괴, 편측 라벨 스무딩), BLIP 이미지-텍스트 검색(ITM·ITC)과 VQA, Stable Diffusion(text-to-image, image-to-image)

## 📖 훈련 교재

- 파이썬 텍스트 마이닝 완벽 가이드
- RAG 시스템 구축을 위한 랭체인 실전 가이드
- 요즘 AI 에이전트 개발 (LLM, RAG, ADK, MCP, LangChain, A2A, LangGraph)
- 런팟(RunPod) 사용자 가이드

## 🚀 프로젝트

LLM 연동한 내외부 문서 기반 질의 응답 시스템

## 📂 폴더 구조

- `nlp/` — 토큰화, 형태소 분석, 임베딩, 코사인 유사도, RNN, Transformer, BERT, 문장 임베딩
- `llm-api/` — OpenAI API, 프롬프트 엔지니어링
- `langchain/` — Chain과 LCEL, 대화형 챗봇, 외부 검색 도구, ReAct 에이전트
- `rag/` — 문서 로드와 분할, 임베딩, 벡터 저장소(FAISS, Chroma), 희소 검색(BM25), 하이브리드 검색
- `langgraph/` — 상태(State), 노드와 엣지, 조건부 분기, 싱글·멀티 에이전트 챗봇, 비동기 처리, 체크포인터, 구조화된 출력
- `seoul-commercial-agent/` — 서울시 상권 데이터 적재, Text-to-SQL 분석 에이전트
- `mcp-tools/` — 모듈 분리와 `if __name__` 가드, MCP 도구 서버와 클라이언트, 도구 안에서 LLM 실행, 다중 서버와 감독자 패턴
- `fine-tuning/` — 파인튜닝 개념(PEFT·LoRA·QLoRA), sLLM, 모델 평가 방법론, 전체 파인튜닝·QLoRA 실습
- `multimodal/` — 컴퓨터 비전 기초, 합성곱 연산, 이미지 분류·탐지·캡셔닝, 임베딩 유사도, CLIP, 생성 모델(GAN·Stable Diffusion)

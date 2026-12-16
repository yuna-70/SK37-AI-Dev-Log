# SK37-AI-Dev-Log

SK Networks Family AI Camp 37기 학습 기록 | 파이썬 기초부터 AI 서비스 개발까지

---

## 🗓 커리큘럼 로드맵

| Module | 교과목 | 기간 | 주요 내용 | 상태 |
|---|---|---|---|---|
| 1 | 프로그래밍과 데이터 기초 | 14일 (112h) | Python, Database(SQL), Web Crawling | ✅ 완료 |
| 2 | 데이터 분석과 머신러닝/딥러닝 | 23일 (184h) | 데이터 분석, 모델 검증 및 평가, 머신러닝, 딥러닝 | ✅ 완료 |
| 3 | LLM (초거대언어모델) | 29일 (232h) | 자연어 데이터 준비, 자연어 딥러닝, LLM, 프롬프트 엔지니어링, 파인튜닝, 멀티모달 | ✅ 완료 |
| 4 | AI 활용 애플리케이션 개발 | 16일 (128h) | 화면구현, Django Framework, 리눅스, SW공학, 클라우드 | 🟢 진행중 |
| 5 | 최종 프로젝트 | 38일 (304h) | 다중 에이전트 기반 서비스 개발 (팀 프로젝트) | ⬜ 예정 |

상태 표시: 🟢 진행중 · ✅ 완료 · ⬜ 예정

---

## 🚀 프로젝트

| 차수 | 프로젝트 | 기술 스택 | 링크 |
|---|---|---|---|
| 1차 | 전국 자동차 신규등록 현황 및 기업 FAQ 조회 시스템 | Streamlit, MySQL, PyMySQL, pandas, Altair, 공공 API, Selenium | [바로가기](https://github.com/yuna-70/car-registration-dashboard) |
| 2차 | 호텔 예약 취소 예측 | Python, pandas, scikit-learn, XGBoost, Streamlit | [바로가기](https://github.com/yuna-70/Customer-Churn-Prediction-App) |
| 3차 | 분리수거 질의응답 챗봇 (RAG) | LangChain, LangGraph, Chroma, MCP, OpenAI API | [바로가기](https://github.com/yuna-70/recycle-rag-chatbot) |

---

## 📂 폴더 구조

- [module1-python-data-basics](./module1-python-data-basics)
  - `python/` — 자료형, 함수, 제어문, 예외처리, 클래스, Streamlit
  - `sql/` — DB 설계, CRUD, JOIN, 인덱스, 뷰, PyMySQL 연동
  - `web-crawling/` — Open API, BeautifulSoup, Selenium
  - `git/` — Git/GitHub, Branch, GitHub Flow
- [module2-ml-dl](./module2-ml-dl)
  - `data-analysis/` — NumPy, pandas, 데이터 전처리, EDA, 시각화
  - `machine-learning/` — 전처리, 회귀·분류, 앙상블, 모델 검증 및 평가
  - `deep-learning/` — 퍼셉트론, 활성화 함수, 오차역전파, 최적화, PyTorch MLP
- [module3-llm](./module3-llm)
  - `nlp/` — 토큰화, 형태소 분석, 임베딩, RNN, Transformer, BERT
  - `llm-api/` — OpenAI API, 프롬프트 엔지니어링
  - `langchain/` — Chain과 LCEL, 대화형 챗봇, 도구, ReAct 에이전트
  - `rag/` — 문서 분할, 벡터 저장소(FAISS·Chroma), BM25, 하이브리드 검색
  - `langgraph/` — 상태와 그래프, 조건부 분기, 멀티 에이전트, 체크포인터
  - `seoul-commercial-agent/` — 서울시 상권 데이터 적재, Text-to-SQL 분석 에이전트
  - `mcp-tools/` — MCP 도구 서버와 클라이언트, 다중 서버와 감독자 패턴
  - `fine-tuning/` — PEFT·LoRA·QLoRA, sLLM, 모델 평가 방법론
  - `multimodal/` — 컴퓨터 비전, 이미지 분류·탐지·캡셔닝, CLIP, GAN·Stable Diffusion
- [module4-ai-app-dev](./module4-ai-app-dev)
  - `frontend/` — 화면구현 (CSS, JavaScript)
  - `django/` · `linux/` · `software-engineering/` · `cloud/` (예정)
- module5-final-project (예정)

---

## 📝 학습 기록 방식

각 주제 폴더의 README에 날짜별로 정리합니다.

- **개념**: 그날 배운 핵심 개념
- **왜 이렇게 코딩했는가**: 코드에 담긴 판단 근거
- **막혔던 부분 / 이해 포인트**: 실제로 겪은 에러와 해결 과정

---

## 🛠 사용 기술

**언어 · DB**: Python 3.12, MySQL 8.2, SQL, HTML, CSS, JavaScript  
**데이터 · 머신러닝**: pandas, NumPy, scikit-learn, XGBoost, PyTorch  
**LLM · AI**: OpenAI API, LangChain, LangGraph, MCP, HuggingFace Transformers, FAISS, Chroma  
**시각화**: matplotlib, seaborn, plotly, Altair  
**데이터 수집**: requests, BeautifulSoup, Selenium  
**프레임워크**: Streamlit  
**협업 도구**: Git, GitHub

> 진도에 따라 업데이트 예정: Django, 리눅스, AWS 등

---

## 💛 함께 보면 좋은 기록

주간 회고 블로그: https://velog.io/@yuna70/posts

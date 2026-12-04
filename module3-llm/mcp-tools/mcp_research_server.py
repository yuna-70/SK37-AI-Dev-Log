"""TIL: MCP 시장 조사 도구 서버 (TavilySearch) (2026-12-03) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 / 클래스 / 함수 임포트
import os
from typing import Any
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from mcp.server.mcpserver import MCPServer


# 2. .env 파일에서 API Key 가져오기
## 클라이언트가 이 파일을 별도 프로세스로 띄우므로 작업 디렉터리를 알 수 없음
## 그래서 이 파일이 있는 폴더를 기준으로 절대 경로를 만들어 지정함
folder_path = os.path.dirname(os.path.abspath(__file__))

env_file_path = os.path.join(folder_path, ".env")
load_dotenv(env_file_path)


# 3. 도구 서버 생성
## 클라이언트의 mcp_config에 적은 서버 이름과 같아야 함
mcp = MCPServer(name="MarketResearchExpert")


# 4. 도구 함수의 입력 데이터 전용 자료형 정의
class ResearchInput(BaseModel):
    topic: str = Field(description="조사할 시장 또는 주제")


# 5. 검색 도구 생성
## 주제와 관련성이 가장 높은 결과 3개만 가져옴
tavily = TavilySearch(max_results=3)


# 6. 도구 등록
@mcp.tool()
def conduct_market_research(input_data: ResearchInput) -> dict[str, Any]:
    """
    사용자가 요청한 주제를 TavilySearch로 검색하고, 에이전트가 읽기 좋은 구조로 가공해 반환합니다.
    - 성공 시: {"status": "success", "results": [{"source": "...", "content": "..."}, ...]}
    - 실패 시: {"status": "error", "message": "..."}
    형태의 딕셔너리를 반환합니다.
    """

    try:
        ## 6-1. 웹 검색 실행
        user_query = input_data.topic
        results = tavily.invoke(user_query)

        ## 6-2. 검색 결과에서 "results" 키 추출
        ## 응답이 딕셔너리가 아닐 수도 있으므로 먼저 확인하고, 아니면 빈 리스트로 둠
        if isinstance(results, dict):
            raw_items = results.get("results", [])
        else:
            raw_items = []

        ## 6-3. 전처리
        ## 검색 결과에는 점수·원문 등 여러 키가 섞여 오는데,
        ## 보고서 작성에 필요한 출처와 본문만 남겨 LLM에 넘길 양을 줄임
        processed = []

        for item in raw_items:
            if isinstance(item, dict):
                processed.append(
                    {"source": item.get("url"), "content": item.get("content")}
                )

        ## 6-4. 성공 시 약속된 형태로 반환
        return {"status": "success", "results": processed}

    except Exception as e:
        ## 서버를 죽이지 않고 실패도 약속된 형태의 딕셔너리로 반환함
        ## 중괄호로 감싸면 집합(set)이 되어 JSON으로 변환되지 않으므로 str() 그대로 넣음
        return {"status": "error", "message": str(e)}


# 7. 서버 실행
## 클라이언트가 이 파일을 python으로 직접 실행시키므로 가드가 반드시 필요함
if __name__ == "__main__":
    mcp.run(transport="stdio")

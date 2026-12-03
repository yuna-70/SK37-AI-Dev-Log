"""TIL: MCP 도구 안에서 PydanticAI Agent 실행하기 (2026-12-01) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 / 클래스 / 함수 임포트
import os
from typing import Any
from pydantic import BaseModel, Field
from pydantic_ai import Agent
from dotenv import load_dotenv
from mcp.server.mcpserver import MCPServer


# 2. .env 파일에서 API Key 가져오기
## 클라이언트가 이 파일을 별도 프로세스로 띄우므로 작업 디렉터리가 어디가 될지 알 수 없음
## 그래서 ".env"라고만 적지 않고, 이 파일이 있는 폴더를 기준으로 절대 경로를 만들어 지정함
folder_path = os.path.dirname(os.path.abspath(__file__))
env_file_path = os.path.join(folder_path, ".env")

load_dotenv(env_file_path)

## 사용할 모델 이름
## .env의 OPENAI_MODEL로 관리해 모델이 바뀌어도 코드를 고치지 않아도 되게 함
## .env에 값이 없으면 두 번째 인자가 기본값으로 쓰임
model_name = os.getenv("OPENAI_MODEL", "gpt-6-luna")


# 3. 도구 서버 생성
mcp = MCPServer(name="ReportWritingExpert")


# 4. 최종 보고서의 출력 형식 정의
## 검사 기준은 description이 아니라 타입
## strategic_advice를 str로 두면 제언 여러 개가 문장 하나로 뭉쳐 오고,
## list[str]로 두면 항목별로 쪼개져서 옴
class FinalReport(BaseModel):
    title: str = Field(description="보고서 제목")
    market_trend: str = Field(description="시장 트렌드 분석")
    strategic_advice: list[str] = Field(description="전략적 제언 사항")


# 5. 보고서 작성 Agent 생성
## output_type에 지정한 형식을 LLM이 지키도록 강제함
report_agent = Agent(
    model=f"openai:{model_name}",
    output_type=FinalReport,
    system_prompt="당신은 수집된 데이터를 바탕으로 전문적인 기업 분석 보고서를 작성하는 전문가입니다.",
)


# 6. 도구 등록
## Agent 실행을 await해야 하므로 도구 함수 자체를 async def로 정의함
@mcp.tool()
async def write_final_report(research_data: str) -> dict[str, Any]:
    """
    수집된 시장 조사 데이터를 분석하여 사전에 정의된 형식에 맞게 보고서를 생성합니다.
    - 성공 시: {"status": "success", "report": {"title": ..., "market_trend": ..., "strategic_advice": [...]}}
    - 실패 시: {"status": "error", "message": "..."}
    형태의 딕셔너리를 반환합니다.
    """

    try:
        ## PydanticAI Agent 비동기 실행
        result = await report_agent.run(
            user_prompt=f"다음 데이터를 바탕으로 최종 보고서를 마크다운 형식으로 작성하세요: {research_data}"
        )

        ## result.output은 FinalReport 객체이지 딕셔너리가 아님
        ## model_dump()로 바꿔야 JSON으로 변환되어 클라이언트까지 전달됨
        return {"status": "success", "report": result.output.model_dump()}

    except Exception as e:
        ## 서버를 죽이지 않고 실패도 약속된 형태로 반환함
        return {"status": "error", "message": str(e)}


# 7. 서버 실행
## transport="stdio": 표준 입출력을 통로로 삼아 클라이언트와 메시지를 주고받는 방식
if __name__ == "__main__":
    mcp.run(transport="stdio")

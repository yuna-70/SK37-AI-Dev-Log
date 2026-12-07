"""TIL: MCP Host — 다중 서버 + 감독자(Supervisor) 패턴 에이전트 (2026-12-03) — 개념 설명은 README.md 참고"""

# 작업 흐름: 사용자 요청 -> supervisor(다음 단계 결정) -> research(검색 도구)
#            -> supervisor -> report(보고서 작성 도구) -> END

# 1. 필요한 라이브러리 / 모듈 / 클래스 / 함수 임포트
## partial: 함수에 인자 일부를 미리 묶어 새 함수를 만드는 도구
import os
import sys
import json
import asyncio
from functools import partial
from typing import Annotated, Any, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from pydantic_ai import Agent
from langchain.mcp import MCPAdapter
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver


# 2. 환경 설정
## 서버 파일과 .env를 이 파일 기준 절대 경로로 찾음
folder_path = os.path.dirname(os.path.abspath(__file__))

env_file_path = os.path.join(folder_path, ".env")
load_dotenv(env_file_path)

## 사용할 모델 이름
## .env의 OPENAI_MODEL로 관리해 모델이 바뀌어도 코드를 고치지 않아도 되게 함
## .env에 값이 없으면 두 번째 인자가 기본값으로 쓰임
model_name = os.getenv("OPENAI_MODEL", "gpt-6-luna")


# 3. 도구 호출 결과를 딕셔너리로 변환하는 함수
def parse_tool_response(response: Any) -> dict[str, Any]:
    """
    MCP 도구가 돌려준 결과를 파이썬 딕셔너리로 변환한다.
    리스트([{"type": "text", "text": "..."}]), JSON 문자열, 딕셔너리를 모두 처리한다.
    """

    ## 3-1. 이미 딕셔너리면 그대로
    if isinstance(response, dict):
        return response

    ## 3-2. 리스트면 text 조각을 모아 JSON으로 읽음
    if isinstance(response, list):
        text_parts = []

        for item in response:
            if isinstance(item, dict) and item.get("type") == "text":
                text_parts.append(item.get("text", ""))

        raw_text = "".join(text_parts)

        if not raw_text:
            return {"status": "error", "message": "빈 응답을 수신했습니다."}

        return json.loads(raw_text)

    ## 3-3. JSON 문자열이면 변환
    if isinstance(response, str):
        return json.loads(response)

    ## 3-4. 어느 경우도 아니면 None을 돌려주지 않고 약속된 형태로 반환
    return {"status": "error", "message": "지원하지 않는 응답 형식입니다."}


# 4. 다중 서버 환경에서 도구를 안전하게 찾는 함수
def get_tool(tool_map: dict[str, Any], server_name: str, tool_name: str) -> Any:
    """
    서버를 2개 이상 연결하면 도구 이름이 '{서버이름}_{도구명}'으로 접두사가 붙는다.
    접두사가 붙은 이름을 먼저 찾고, 없으면 원래 이름으로 조회한다.
    """

    prefixed_name = f"{server_name}_{tool_name}"

    ## 연결된 서버가 2개 이상일 때
    if prefixed_name in tool_map:
        return tool_map[prefixed_name]

    ## 연결된 서버가 1개일 때
    if tool_name in tool_map:
        return tool_map[tool_name]

    raise KeyError(
        f"도구를 찾을 수 없습니다: '{prefixed_name}' 또는 '{tool_name}'. "
        f"현재 로드된 도구 목록: {list(tool_map.keys())}"
    )


# 5. 그래프 상태 정의
class AgentState(BaseModel):
    ## 대화 메시지 누적
    messages: Annotated[list[BaseMessage], add_messages] = []
    ## 검색 결과 저장
    research_raw: str = ""
    ## 다음에 갈 단계
    ## Literal은 정해둔 값만 허용하므로 오타로 엉뚱한 노드 이름이 들어가는 것을 막음
    next_step: Literal["research", "report", "end"] = "research"


# 6. 감독자 에이전트의 출력 형식 정의
## 다음 노드만 돌려주면 왜 그렇게 정했는지 알 수 없어, 판단 근거도 함께 받음
class RouteResponse(BaseModel):
    next_action: Literal["research", "report"] = Field(description="다음에 수행할 작업 노드")
    reasoning: str = Field(description="이 노드를 선택한 이유")


# 7. PydanticAI 기반 감독자 에이전트
## output_type을 Literal로 고정해 두면 LLM이 노드 이름을 지어내지 못함
router_agent = Agent(
    model=f"openai:{model_name}",
    output_type=RouteResponse,
    system_prompt=(
        "당신은 시장 조사 워크플로우를 관리하는 감독관입니다. "
        "1. 조사가 필요하면 'research'를 선택하세요. "
        "2. 조사 데이터가 충분하면 'report'를 선택하세요. "
    ),
)


# 8. 노드 함수 정의

## 8-1. 감독자 노드: 다음 단계를 결정
async def supervisor_node(state: AgentState) -> dict:
    print("[Node: Supervisor] PydanticAI가 워크플로우를 분석 중...")
    print("-" * 80)

    ### 사용자 질문 추출
    if state.messages:
        last_msg = state.messages[-1].content
    else:
        last_msg = "시작"

    ### 검색 결과가 이미 있는지를 함께 알려줘야 report로 넘어갈 시점을 판단할 수 있음
    prompt = f"사용자 질문: {last_msg}\n현재 수집 데이터 유무: {bool(state.research_raw)}"

    result = await router_agent.run(user_prompt=prompt)

    print(f"AI 판단: {result.output.next_action} (이유: {result.output.reasoning})")
    print("-" * 80)

    return {"next_step": result.output.next_action}


## 8-2. 검색 노드: MarketResearchExpert 서버의 도구 실행
async def research_node(state: AgentState, tool_map: dict[str, Any]) -> dict:
    print("[Node: Research] MCP MarketResearchExpert 서버 호출 중...")
    print("-" * 80)

    research_tool = get_tool(tool_map, "MarketResearchExpert", "conduct_market_research")

    query = state.messages[-1].content

    raw_response = await research_tool.ainvoke({"input_data": {"topic": query}})

    ### 다음 노드에 넘기기 전에 딕셔너리로 정리한 뒤 다시 JSON 문자열로 만듦
    ### 상태의 research_raw가 str이라 문자열로 넣어야 함
    parsed_data = parse_tool_response(raw_response)
    clean_research_json = json.dumps(parsed_data, ensure_ascii=False)

    return {"research_raw": clean_research_json}


## 8-3. 보고서 노드: ReportWritingExpert 서버의 도구 실행
async def report_node(state: AgentState, tool_map: dict[str, Any]) -> dict:
    print("[Node: Report] MCP ReportWritingExpert 서버 호출 및 최종 보고서 생성...")
    print("-" * 80)

    report_tool = get_tool(tool_map, "ReportWritingExpert", "write_final_report")

    raw_response = await report_tool.ainvoke({"research_data": state.research_raw})

    try:
        data = parse_tool_response(raw_response)

        ### 서버와 약속한 대로 status가 success인지 먼저 확인
        if data.get("status") == "success":
            r = data["report"]

            #### 서버가 돌려준 딕셔너리를 사람이 읽을 마크다운으로 조립
            report_md = (
                f"# {r['title']}\n\n"
                f"## 시장 트렌드\n{r['market_trend']}\n\n"
                f"## 전략적 제언\n" + "\n".join(r["strategic_advice"])
            )

            return {"messages": [AIMessage(content=report_md)], "next_step": "end"}
        else:
            error_msg = data.get("message", "알 수 없는 서버 오류")

            print(f"[Report Node] 서버 측 오류 메시지: {error_msg}")
            print("-" * 80)

            return {
                "messages": [AIMessage(content=f"보고서 생성 실패: {error_msg}")],
                "next_step": "end",
            }

    except Exception as e:
        print(f"[Report Node] 치명적 런타임 오류 발생: {e}")

        return {
            "messages": [AIMessage(content=f"시스템 런타임 오류가 발생했습니다: {e}")],
            "next_step": "end",
        }


# 9. 라우팅 함수
## 상태만 읽고 다음 노드 이름을 돌려주므로 LLM을 부르지 않고, 그래서 async가 아님
def route_next_step(state: AgentState) -> str:
    if state.next_step == "research":
        return "research"
    elif state.next_step == "report":
        return "report"
    else:
        return END


# 10. 메인 함수 정의
async def main():
    ## 10-1. 서버 두 개를 한 클라이언트에 연결하는 설정
    ## 최상위 키는 "mcpServers"이고, 그 아래 서버 이름마다 실행 방법을 적음
    mcp_config = {
        "mcpServers": {
            "MarketResearchExpert": {
                "command": sys.executable,
                "args": [os.path.join(folder_path, "mcp_research_server.py")],
            },
            "ReportWritingExpert": {
                "command": sys.executable,
                "args": [os.path.join(folder_path, "mcp_report_server.py")],
            },
        }
    }

    try:
        ## 10-2. 클라이언트 생성
        ## async with 블록을 나가는 순간 서버 프로세스가 정리되므로,
        ## 도구를 실제로 쓰는 그래프 실행까지 전부 이 블록 안에서 해야 함
        async with MCPAdapter(mcp_config) as client:

            ### 10-3. 도구 목록 가져오기
            ### 이름이 "{서버이름}_{도구명}" 형태로 옴
            tools = await client.list_tools()

            if not tools:
                print("[WARNING] 서버로부터 불러온 도구가 없습니다.")
                return

            ### 10-4. 이름으로 바로 꺼내 쓸 수 있게 딕셔너리로 바꿈
            tool_map = {}

            for tool in tools:
                tool_map[tool.name] = tool

            print(f"도구 목록 사전 키(실제 등록된 도구명): {list(tool_map.keys())}")
            print(f"{len(tools)}개의 MCP 전문가 도구 로드 완료.")
            print("-" * 80)

            ### 10-5. 그래프 구성
            workflow = StateGraph(AgentState)

            #### LangGraph는 노드 함수에 상태 하나만 넘겨주므로,
            #### tool_map을 함께 쓰려면 partial로 미리 묶어 둬야 함
            workflow.add_node("supervisor", supervisor_node)
            workflow.add_node("research", partial(research_node, tool_map=tool_map))
            workflow.add_node("report", partial(report_node, tool_map=tool_map))

            workflow.set_entry_point("supervisor")

            #### 감독자에서만 길이 갈라짐
            workflow.add_conditional_edges(
                "supervisor",
                route_next_step,
                {
                    "research": "research",
                    "report": "report",
                    END: END,
                },
            )

            #### 검색이 끝나면 다시 감독자에게 돌아가 다음 단계를 묻고,
            #### 보고서가 끝나면 바로 종료함
            workflow.add_edge("research", "supervisor")
            workflow.add_edge("report", END)

            ### 10-6. 체크포인터 연결 후 대화 시작
            db_file = os.path.join(folder_path, "mcp_multi_agent.sqlite")

            async with AsyncSqliteSaver.from_conn_string(db_file) as memory:
                agent = workflow.compile(checkpointer=memory)

                #### 사번이나 이메일을 thread_id로 쓰면 사용자별로 대화를 따로 관리할 수 있음
                emp_id = "yb@aicompany.com"
                config = {"configurable": {"thread_id": emp_id}}

                print(f"대화 ID: {emp_id}")

                while True:
                    user_input = input("\n사용자 (종료하려면 'exit'): ").strip()

                    if user_input.lower() == "exit":
                        print("시스템을 종료합니다.")
                        break

                    try:
                        final_state = await agent.ainvoke(
                            {
                                "messages": [HumanMessage(content=user_input)],
                                "research_raw": "",
                            },
                            config=config,
                        )

                        ##### 마지막 메시지(AIMessage)가 최종 보고서
                        final_report = final_state["messages"][-1].content

                        print(f"\nAI 분석 결과:\n{final_report}")

                    except Exception as e:
                        print(f"시스템 오류: {e}")

    except Exception as e:
        print(f"MCP 연결 실패: {e}")
        return


# 11. 실행
if __name__ == "__main__":
    asyncio.run(main())

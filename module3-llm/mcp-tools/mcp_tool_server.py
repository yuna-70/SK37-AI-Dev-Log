"""TIL: MCP 도구 서버 만들기 (2026-11-30) — 개념 설명은 README.md 참고"""

# 1. 필요한 모듈 / 클래스 임포트
from typing import Any
from pydantic import BaseModel, Field
from mcp.server.mcpserver import MCPServer


# 2. 도구 서버 생성
## name은 클라이언트가 이 서버를 식별할 때 쓰는 이름
mcp_server = MCPServer(name="GreetingServer")


# 3. 도구 함수의 입력 데이터 전용 자료형 정의
## PydanticAI에서 output_type으로 LLM의 출력을 고정했던 것과 같은 발상
## 여기서는 출력이 아니라 "도구의 입력"을 고정하는 용도
class GreetingInput(BaseModel):
    name: str = Field(description="인사할 사람의 이름")
    language: str = Field(description="사용할 언어 ('한국어', 'English')")


# 4. 파이썬 함수를 도구로 등록
## 데코레이터를 붙이면 함수 이름이 도구 이름이 되고, docstring이 도구 설명이 됨
## 클라이언트와 LLM은 이 설명만 보고 도구를 쓸지 판단하므로 docstring이 곧 인터페이스임
@mcp_server.tool()
def create_greeting(input_data: GreetingInput) -> dict[str, Any]:
    """
    입력 받은 이름과 언어로 인사 메시지를 생성합니다.
    - 성공 시: {"result": {"greeting": "..."}}
    - 실패 시: {"error": "..."}
    형태의 딕셔너리를 반환합니다.
    """

    try:
        ## 지원하는 언어(key)와 인사말(value) 연결
        messages = {
            "한국어": f"안녕하세요. {input_data.name}님! 만나서 반갑습니다.",
            "English": f"Hello. {input_data.name}! It's a pleasure to meet you.",
        }

        ## 지원하지 않는 언어가 들어오면 KeyError 대신 None을 받음
        message = messages.get(input_data.language)

        if not message:
            ### 어떤 언어가 되는지 함께 알려주기 위해 직접 예외를 발생시킴
            ### 아래 except가 이 예외를 받아 error 딕셔너리로 바꿔줌
            supported_language = list(messages.keys())

            raise ValueError(
                f"{input_data.language}는 지원하지 않는 언어입니다. 지원되는 언어: {supported_language}"
            )

        ## 성공 시 약속된 형태로 반환
        return {"result": {"greeting": message}}

    except Exception as e:
        ## 서버가 죽는 대신 실패도 약속된 형태의 딕셔너리로 반환함
        ## 서버가 멈추면 클라이언트도 같이 멈추므로, 실패를 정상적인 응답으로 돌려줘야 함
        error_message = f"인사말 생성 중 오류 발생: {e}"

        return {"error": error_message}


# 5. 서버 실행
## 클라이언트가 이 파일을 python으로 직접 실행시키므로 가드가 반드시 필요함
if __name__ == "__main__":
    mcp_server.run()

"""TIL: MCP 클라이언트로 도구 서버를 띄우고 도구를 호출하기 (2026-11-30) — 개념 설명은 README.md 참고"""

# 1. 필요한 라이브러리 / 모듈 / 클래스 임포트
import os
import sys
import json
import asyncio
from typing import Any
from langchain.mcp import MCPAdapter


# 2. 실행 파일이 있는 폴더 경로 추출
## __file__은 현재 실행되는 파일의 경로
## 터미널의 현재 위치가 어디든 서버 파일을 찾을 수 있게 절대 경로로 만듦
folder_path = os.path.dirname(os.path.abspath(__file__))

print(f"실행 파일의 폴더 경로: {folder_path}")


# 3. 도구 호출 결과를 딕셔너리로 변환하는 함수 정의
## 서버 응답이 딕셔너리로 올 때도 있고, 리스트나 JSON 문자열로 올 때도 있음
## 들어온 자료형을 isinstance로 먼저 확인하고 각각 다르게 처리함
def parse_tool_response(response: Any) -> dict[str, Any]:
    ## 3-1. 이미 딕셔너리면 그대로 반환
    if isinstance(response, dict):
        return response

    ## 3-2. 리스트면 [{"type": "text", "text": "..."}] 형태
    if isinstance(response, list):
        ### 추출한 텍스트를 순서대로 담을 빈 리스트
        text_parts = []

        for item in response:
            ### 딕셔너리이고 type이 text인 요소만 골라냄
            if isinstance(item, dict) and item.get("type") == "text":
                #### 키가 없으면 KeyError 대신 빈 문자열을 받도록 get을 씀
                text_value = item.get("text", "")

                text_parts.append(text_value)

        ### 쪼개져서 온 텍스트를 하나로 합침
        raw_text = "".join(text_parts)

        if raw_text:
            #### JSON 문자열 -> 딕셔너리
            return json.loads(raw_text)
        else:
            return {"error": "빈 응답을 수신했습니다."}

    ## 3-3. JSON 문자열이면 딕셔너리로 변환
    if isinstance(response, str):
        return json.loads(response)

    ## 3-4. 위 세 가지에 모두 해당하지 않는 경우
    return {"error": "지원하지 않는 응답 형식입니다."}


# 4. 메인 함수 정의
async def main():
    ## 4-1. 클라이언트 생성에 필요한 설정
    ## 클라이언트는 서버를 import하지 않고, "이 파이썬으로 이 파일을 실행해라"라고 적어둠
    ## sys.executable은 지금 켜져 있는 가상 환경의 파이썬 경로
    ## 서버를 클라이언트와 같은 환경에서 실행해 모듈을 못 찾는 오류를 막음
    config = {
        "mcpServers": {
            "GreetingServer": {
                "command": sys.executable,
                "args": [os.path.join(folder_path, "mcp_tool_server.py")],
            }
        }
    }

    ## 클라이언트 생성부터 도구 호출까지 어디서 터져도 받아내기 위한 포괄적 처리
    try:
        ## 4-2. 클라이언트 생성
        ## async with를 쓰면 블록이 끝날 때 서버 프로세스를 알아서 정리해줌
        async with MCPAdapter(config) as client:

            ### 4-3. 서버가 제공하는 도구 목록 가져오기
            tools = await client.list_tools()

            print(f"도구 목록: {tools}")

            if not tools:
                #### 경고만 출력하고 넘어가면 아래 tools[0]에서 IndexError가 나므로 여기서 끝냄
                print("[WARNING] 서버로부터 불러온 도구가 없습니다.")
                return

            ### 4-4. 도구 설정 -> 도구 목록 리스트 인덱싱
            greeting_tool = tools[0]

            ### 4-5. 도구에 넘길 입력값 생성
            ### 서버의 함수가 input_data: GreetingInput을 받으므로 그 모양에 맞춤
            input_data = {"input_data": {"name": "짱구", "language": "한국어"}}

            ### 4-6. 도구 비동기 실행
            ### 딕셔너리는 서버로 보낼 때 JSON 문자열로 자동 변환됨
            raw_response = await greeting_tool.ainvoke(input_data)

            ### 4-7. 응답을 딕셔너리로 변환
            response_data = parse_tool_response(raw_response)

            print(f"서버로부터 응답 수신 후 가공한 결과: \n{response_data}")
            print("-" * 80)

            ### 4-8. 결과 추출
            ### 서버와 약속한 대로 result 키가 있으면 성공, 없으면 error
            if "result" in response_data:
                print(f"최종 결과: {response_data['result']['greeting']}")
            else:
                print(f"오류 메시지: {response_data['error']}")

    except Exception as e:
        print("클라이언트 실행 중 예측하지 못한 오류가 발생했습니다.")
        print(f"error message: {e}")


# 5. 실행
if __name__ == "__main__":
    asyncio.run(main())

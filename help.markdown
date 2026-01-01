# Skeletan of Client
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

async def main():
    print()

if __name__ == "__main__":
    asyncio.run(main())
"""


# Only 1 Tool Handal - 


import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
import os

SERVER = {
    "MathServer":{
        "transport": "stdio",
        "command": r"C:\Users\ninaw\.local\bin\uv.exe",
        "args": [
            "run",
            "fastmcp",
            "run",
            r"E:\MCP-Clients\main.py"
        ]
    }
}

async def main():
    
    # 1) Server connect with Client
    client = MultiServerMCPClient(SERVER)
    tools = await client.get_tools()

    # print(tools)
    # named_tools = {"name": tool} dect form

    # 2) Fetch tool One By One
    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool
        
    # print(named_tools)

    # 3) Create llm
    llm= ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY")
    )

    # 4) bind tools
    llm_with_tools = llm.bind_tools(tools)

    # 5) prompt

    prompt = "hii"
    response = await llm_with_tools.ainvoke(prompt)

    # print(f"Response:- ",response.tool_calls[0]['name'])

    # 6) Under the Response
    if response.tool_calls:

        tools_names = response.tool_calls[0]['name']
        print("✅ Tool used:-", tools_names)

        tools_args = response.tool_calls[0]['args']

        # print(f"tools_name:- {tools_names}")
        # print(f"tools_args:- {tools_args}")

        tools_result = await named_tools[tools_names].ainvoke(tools_args)

        # print(f"Tools Result:- {tools_result}")

        # 7) result -> llm -> o/p

        tools_result_text = tools_result[0]['text']

        # 8) tool only give a number -> llm to convert into human language
        
        prompt_with_tool = f"{prompt}\nTool Result: {tools_result_text}"

        final_response = await llm.ainvoke(prompt_with_tool)

        print(f"Tools Response:- {final_response.content}")

    else:
        print("Chat Response:", response.content)

if __name__ == "__main__":
    asyncio.run(main())


User → LLM → (tool? yes/no)
           → Tool → Result → LLM → Final Answer
           → Chat → Direct Answer
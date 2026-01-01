
# ##### skelatan 
# import asyncio
# from langchain_mcp_adapters.client import MultiServerMCPClient

# async def main():
#     print()

# if __name__ == "__main__":
#     asyncio.run(main())


import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
import os

SERVERS = {
    "MathServer":{
        "transport": "stdio",
        "command": r"C:\Users\ninaw\.local\bin\uv.exe",
        "args": [
            "run",
            "fastmcp",
            "run",
            r"E:\MCP-Clients\main.py"
        ]
    },
    "TodoServer": {
        "transport": "stdio",
        "command": "C:\\Users\\ninaw\\.local\\bin\\uv.exe",
        "args": [
        "run",
        "--with",
        "fastmcp",
        "fastmcp",
        "run",
        "E:\\Local-Todo-Server\\main.py"
      ],
      "env": {}
    },
    "playwright": {
      "transport": "stdio",
      "command": "npx",
      "args": [
        "@playwright/mcp@latest"
      ],
      "env": {}
    },
}


async def main():
    
    # 1) Server connect with Client
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()

    # 2) Fetch tool One By One
    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool
    
    print("Availeble Tools:- ", named_tools.keys())
        
    # 3) Create llm

    api_key = os.getenv("GROQ_API_KEY")
    llm= ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=api_key
    )

    # 4) bind tools
    llm_with_tools = llm.bind_tools(tools)

    # 5) prompt

    prompt = "Add a todo - Laptop bay at 5 pm"
    response = await llm_with_tools.ainvoke(prompt)

    # 6) Under the Response
    
    if response.tool_calls:

        tool_messages =[]

        for tc in response.tool_calls:
            tools_names = tc['name']
            tools_args = tc['args']

            print("✅ Tool used:-", tools_names)
            tools_result = await named_tools[tools_names].ainvoke(tools_args)

            # 7) result -> llm -> o/p

            tools_result_text = str(tools_result)[:500]
            tool_messages.append(tools_result_text)

        # 8) tool only give a number -> llm to convert into human language

        prompt_with_tool = f"{prompt}\nTool Result: {', '.join(tool_messages)}"
        final_response = await llm.ainvoke(prompt_with_tool)

        print(f"Tools Response:- {final_response.content}")

    else:
        print("Chat Response:", response.content)

if __name__ == "__main__":
    asyncio.run(main())

# client_streamlit.py
import asyncio
import streamlit as st
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

SERVERS = {
    "MathServer":{
        "transport": "stdio",
        "command": r"C:\Users\ninaw\.local\bin\uv.exe",
        "args": ["run","fastmcp","run", r"E:\MCP-Clients\main.py"]
    },
    "TodoServer": {
        "transport": "stdio",
        "command": r"C:\Users\ninaw\.local\bin\uv.exe",
        "args": ["run","--with","fastmcp","fastmcp","run", r"E:\Local-Todo-Server\main.py"],
        "env": {}
    },
    "playwright": {
        "transport": "stdio",
        "command": "npx",
        "args": ["@playwright/mcp@latest"],
        "env": {}
    },
    "ExpenseTracker": {
      "transport": "stdio",
      "command": "C:\\Users\\ninaw\\.local\\bin\\uv.exe",
      "args": ["run","--with","fastmcp","fastmcp","run","C:\\Users\\ninaw\\OneDrive\\Desktop\\Local_Mcp_Server\\main.py"],
      "env": {}
    }
}

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("MCP + LLM Streamlit Client")
st.markdown("Enter your prompt below to interact with MCP servers.")

prompt = st.text_input("Your Prompt:")

if "responses" not in st.session_state:
    st.session_state["responses"] = []

# -----------------------------
# Async function same as original
# -----------------------------
async def run_prompt(prompt_text):
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()
    named_tools = {tool.name: tool for tool in tools}

    api_key = os.getenv("GROQ_API_KEY")
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=api_key
    )

    llm_with_tools = llm.bind_tools(tools)

    response = await llm_with_tools.ainvoke(prompt_text)

    if response.tool_calls:
        tool_messages = []
        for tc in response.tool_calls:
            tools_names = tc['name']
            tools_args = tc['args']

            st.write("✅ Tool used:", tools_names)
            tools_result = await named_tools[tools_names].ainvoke(tools_args)

            tools_result_text = str(tools_result)[:500]
            tool_messages.append(tools_result_text)

        prompt_with_tool = f"{prompt_text}\nTool Result: (tool_messages)"
        final_response = await llm.ainvoke(prompt_with_tool)

        return final_response.content
    else:
        return response.content

# -----------------------------
# Run async function with Streamlit
# -----------------------------
if prompt:
    st.info("Processing...")
    response_text = asyncio.run(run_prompt(prompt))
    st.session_state["responses"].append((prompt, response_text))

# Display all previous responses
for p, r in st.session_state["responses"][::-1]:
    st.markdown(f"**You:** {p}")
    st.markdown(f"**AI:** {r}")
    st.markdown("---")

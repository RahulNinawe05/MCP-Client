# MCP-Client
**MCP-Client** is a Python-based implementation of an **MCP (Model Context Protocol) client** — designed to connect your Python environment with MCP-compliant servers to interact with tools, resources, and LLM-powered workflows. MCP enables standardized discovery of tools and remote execution in a unified protocol. 

---
## 🚀 Overview
MCP-Client provides a flexible foundation to build clients that can connect to **MCP servers** and call remote tools programmatically. This project includes:

- Python scripts demonstrating client setup and tool invocation  
- Easy integration with LLM applications and tool ecosystems  
- Support for configuration via Python and JSON

⚡ *Ideal for developers working with MCP servers or building custom agent workflows in Python.*

---

## 🧠 What is MCP (Model Context Protocol)?

The **Model Context Protocol (MCP)** is a standard protocol that allows language models (LLMs) and applications to interact with external tools and services through a well-defined interface. When your client connects to an MCP server, it can discover and call tools that the server exposes, such as data queries, task automations, or custom actions.

---

## 📦 Features

✔️ Connect to MCP servers using Python  
✔️ Discover available tools exposed by servers  
✔️ Execute tool calls and receive structured responses  
✔️ Modular scripts for rapid experimentation and development  
✔️ Ready to integrate into larger Python AI/agent systems

---

## 🧪 Getting Started

### Requirements

Make sure you have:

- Python **3.10+**
- Python package manager (e.g., `pip` or `uv`)

---
### Installation

1. **Clone the repository**
```bash
   git clone https://github.com/RahulNinawe05/MCP-Client.git
   cd MCP-Client
```
2. **Create & activate a virtual environment**

```
python -m venv venv
.\venv\Scripts\activate   # Windows
# or
source venv/bin/activate  # macOS/Linux
```
3. **Install dependencies**
#### If using uv:
```
uv sync
```
#### Or with pip (if requirements provided)
```
pip install -r requirements.txt
```
## 🛠️ Configuration
```
{
    "mcpServers": {
        "MathServer":{
        "transport": "stdio",
        "command": r"path-uv.exe",
        "args": [
            "run",
            "fastmcp",
            "run", 
            r"mcp-server-example"
            ]
        },
    }
}
```

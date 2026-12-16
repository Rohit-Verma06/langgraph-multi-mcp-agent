# LangGraph Multi-MCP Agent

A locally hosted AI assistant built using **LangGraph, Ollama, and Model Context Protocol (MCP)**. It connects multiple MCP servers to a single LLM-powered agent, enabling it to interact with external services through natural language.

## Features

- **Local LLM:** Uses Qwen 3.5 4B through Ollama.
- **Multi-MCP Integration:** Connects multiple MCP servers to one LangGraph agent.
- **Weather Integration:** Retrieves real-time weather information using WeatherAPI.
- **GitHub Integration:** Explores public repositories, reads files, and retrieves commit history.
- **Multiple Transports:** Demonstrates Streamable HTTP communication with local and remote MCP servers.
- **Tool Discovery:** Dynamically discovers and binds tools from connected MCP servers.
- **Conversation Memory:** Maintains conversation state using LangGraph's `InMemorySaver`.

## Architecture

```text
                  User
                   |
                   v
           LangGraph + Ollama
              (Qwen 3.5)
                   |
                   v
            Combined MCP Tools
                   |
                   v
             LangGraph ToolNode
                   |
          +--------+--------+
          |                 |
          v                 v
     Weather MCP        GitHub MCP
       (Local)           (Remote)
          |                 |
          v                 v
       WeatherAPI          GitHub
```

### MCP Connections

| Server | Transport | Endpoint |
|---|---|---|
| Weather MCP | Streamable HTTP | `127.0.0.1:8000/mcp` |
| GitHub MCP | Streamable HTTP | GitHub hosted MCP endpoint |

## Tech Stack

- Python
- Official MCP Python SDK
- FastMCP
- LangChain
- LangGraph
- Ollama
- Qwen 3.5 4B
- WeatherAPI
- GitHub MCP Server

## Project Structure

```text
MCP_tut/
│
├── chatbot.py
├── client.py
├── local_server.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

| File | Responsibility |
|---|---|
| `local_server.py` | Local Weather MCP server |
| `client.py` | Connects to and discovers tools from MCP servers |
| `chatbot.py` | LangGraph agent, Ollama integration and tool orchestration |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/langgraph-multi-mcp-agent.git

cd langgraph-multi-mcp-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv .mcp_venv

.mcp_venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
WEATHER_API_KEY=your_weatherapi_key
GITHUB_TOKEN=your_github_token
```

Obtain your credentials from:

- [WeatherAPI](https://www.weatherapi.com/)
- [GitHub Fine-grained Personal Access Tokens](https://github.com/settings/personal-access-tokens/new)

Use read-only GitHub access for the current integration. Never commit your `.env` file.

### 5. Download the Ollama model

```bash
ollama pull qwen3.5:4b-q4_K_M
```

Make sure Ollama is running.

### 6. Start the Weather MCP server

Open the first terminal:

```bash
python local_server.py
```

### 7. Start the chatbot

Open a second terminal:

```bash
python chatbot.py
```

## Example Queries

**Weather**
```text
What is the current weather in Mumbai?
```

**GitHub**
```text
Give me details about langchain-ai/langgraph.
```

**Repository Contents**
```text
List the files in campusx-official/google-adk-course.
```

**Commit History**
```text
Fetch the latest commits from Rohit-Verma06/MultiModal_CRAG.
```

## Key Learning Outcomes

- Understanding MCP clients, servers and transports.
- Building a custom MCP server using Python.
- Connecting to remote MCP servers.
- Integrating MCP with LangChain and LangGraph.
- Dynamic tool discovery and execution.
- Multi-server tool orchestration.
- Managing conversation state and LLM context.

## Future Improvements

- Build a custom GitHub MCP server using the official Python SDK.
- Integrate additional MCP servers.
- Add persistent conversation memory.
- Improve automated testing and error handling.

---

**Built as a hands-on project to explore multi-server MCP integration with local LLMs and LangGraph.**
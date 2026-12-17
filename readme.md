# LangGraph Multi-MCP Agent

A locally hosted AI assistant built using **LangGraph, Ollama, and the Model Context Protocol (MCP)**.

The application connects multiple MCP servers to a single LLM-powered agent, enabling it to interact with external services through natural language.

## Features

- **Local LLM:** Uses Qwen 3.5 4B through Ollama.
- **Multi-MCP Integration:** Connects multiple MCP servers to a single LangGraph agent.
- **Weather Integration:** Retrieves real-time weather information for cities using WeatherAPI.
- **Stock Market Integration:** Fetches current stock quotes using Finnhub, including stock prices, daily price changes, percentage changes, and other market details.
- **GitHub Integration:** Explores public repositories, reads repository files, and retrieves commit history through GitHub's MCP server.
- **Multiple Server Transports:** Demonstrates Streamable HTTP communication with local and remote MCP servers.
- **Dynamic Tool Discovery:** Discovers tools from connected MCP servers and dynamically binds them to the LLM.
- **Tool Orchestration:** Uses LangGraph's ToolNode and conditional routing to execute appropriate tools.
- **Conversation Memory:** Maintains conversation state using LangGraph's InMemorySaver.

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
                    LangGraph
                      ToolNode
                          |
              +-----------+-----------+
              |                       |
              v                       v
       Local MCP Server          GitHub MCP
          (Weather + Stock)        (Remote)
              |                       |
          +---+---+                   |
          |       |                   |
          v       v                   v
      WeatherAPI Finnhub             GitHub
```

### MCP Connections

| Server | Transport | Endpoint |
|---|---|---|
| Local Weather & Stock MCP | Streamable HTTP | `http://127.0.0.1:8000/mcp` |
| GitHub MCP | Streamable HTTP | GitHub hosted MCP endpoint |

## Tech Stack

- Python
- Official MCP Python SDK (v2)
- LangChain
- LangGraph
- Ollama
- Qwen 3.5 4B
- HTTPX
- WeatherAPI
- Finnhub API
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
| `local_server.py` | Local Weather and Stock MCP server integrating WeatherAPI and Finnhub. |
| `client.py` | Connects to and discovers tools from MCP servers. |
| `chatbot.py` | LangGraph agent, Ollama integration, conversation memory and tool orchestration. |

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Ollama installed
- Git installed
- WeatherAPI account
- Finnhub account
- GitHub Fine-grained Personal Access Token

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/langgraph-multi-mcp-agent.git

cd langgraph-multi-mcp-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv .mcp_venv

# Windows
.mcp_venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
WEATHER_API_KEY=your_weatherapi_key
FINNHUB_API_KEY=your_finnhub_api_key
GITHUB_TOKEN=your_github_token
```

Obtain your credentials from:

- [WeatherAPI](https://www.weatherapi.com/)
- [Finnhub](https://finnhub.io/)
- [GitHub Fine-grained Personal Access Tokens](https://github.com/settings/personal-access-tokens/new)

Use read-only GitHub access for the current integration. Never commit your `.env` file.

### 5. Download the Ollama model

```bash
ollama pull qwen3.5:4b-q4_K_M
```

Make sure Ollama is running.

### 6. Start the local MCP server

Open the first terminal:

```bash
python local_server.py
```

The local server uses Streamable HTTP at:

```text
http://127.0.0.1:8000/mcp
```

### 7. Start the chatbot

Open a second terminal:

```bash
python chatbot.py
```

The chatbot connects to the local and remote MCP servers, discovers their available tools, and makes them accessible to the LangGraph agent.

## Example Queries

**Weather**

```text
What is the current weather in Mumbai?
```

**Stock Market**

```text
What is the current stock price of Apple (AAPL)?
```

```text
Compare the stock prices of AAPL and MSFT.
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
- Building custom MCP tools using the official Python SDK.
- Connecting to locally hosted and remote MCP servers.
- Integrating MCP with LangChain and LangGraph.
- Dynamic tool discovery and execution.
- Combining tools from multiple MCP servers.
- Building LLM-powered tool-calling workflows.
- Managing conversation state using LangGraph checkpointers.
- Working with asynchronous HTTP requests and external REST APIs.

## Future Improvements

- Build a custom GitHub MCP server using the official Python SDK.
- Integrate additional MCP servers and external services.
- Add persistent conversation memory using a database-backed checkpointer.
- Improve automated testing and error handling.
- Add a web-based chatbot interface.

---

**Built as a hands-on project to explore multi-server MCP integration with local LLMs and LangGraph.**
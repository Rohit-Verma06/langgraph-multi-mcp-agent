from pathlib import Path
from langchain.mcp import MCPAdapter
from dotenv import load_dotenv
import os
from fastmcp import Client as FastMCPClient
from fastmcp.client.transports import StreamableHttpTransport
project_dir = Path(__file__).resolve().parent

load_dotenv(project_dir / ".env")
GITHUB_MCP_URL = "https://api.githubcopilot.com/mcp"
WEATHER_MCP_URL = "http://127.0.0.1:8000/mcp/"

def get_local_adapter():
    local_server_transport = StreamableHttpTransport(
        url = WEATHER_MCP_URL
    )
    local_client = FastMCPClient(local_server_transport)
    return MCPAdapter(local_client) 

def get_github_adapter():
    GITHUBACCESSTOKEN = os.getenv("GITHUB_TOKEN")
    if(not GITHUBACCESSTOKEN):
        raise RuntimeError("GITHUB TOKEN NOT AVAILABLE ")

    github_transport = StreamableHttpTransport(
        url  = GITHUB_MCP_URL,
        headers = {
            "Authorization" : f"Bearer {GITHUBACCESSTOKEN}",
            "X-MCP-Toolsets" : "repos",
            "X-MCP-Readonly" : "true"
        }
    )
    githubMCPclient = FastMCPClient(github_transport)
    return MCPAdapter(githubMCPclient)
    


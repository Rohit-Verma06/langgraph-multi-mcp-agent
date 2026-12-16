
import asyncio
import os

from dotenv import load_dotenv
from fastmcp import Client as FastMCPClient
from fastmcp.client.transports import StreamableHttpTransport
from langchain.mcp import MCPAdapter

load_dotenv()

GITHUB_MCP_URL = "https://api.githubcopilot.com/mcp/"


async def main():

    token = os.getenv("GITHUB_TOKEN")

    if not token:
        raise RuntimeError("GITHUB_TOKEN is missing")

    transport = StreamableHttpTransport(
        url=GITHUB_MCP_URL,
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    github_client = FastMCPClient(transport)

    # Keep the adapter connection open during tool execution.
    async with MCPAdapter(github_client) as adapter:

        github_tools = await adapter.list_tools()

        print("Discovered tools:", len(github_tools))

        file_tool = next(
            (
                tool for tool in github_tools
                if tool.name == "get_file_contents"
            ),
            None
        )

        if file_tool is None:
            print("get_file_contents not found!")
            return

        print("\nInvoking LangChain tool...")

        result = await file_tool.ainvoke({
            "owner": "Rohit-Verma06",
            "repo": "MultiModal_CRAG",
            "path": "/"
        })

        print("\nRESULT:")
        print(result)


if __name__ == "__main__":
    asyncio.run(main())


import asyncio
import os

from dotenv import load_dotenv
from fastmcp import Client as FastMCPClient
from fastmcp.client.transports import StreamableHttpTransport
from langchain.mcp import MCPAdapter

load_dotenv()


async def main():

    transport = StreamableHttpTransport(
        url="https://api.githubcopilot.com/mcp/",
        headers={
            "Authorization": f"Bearer {os.getenv('GITHUB_TOKEN')}",
            "X-MCP-Tools": "get_file_contents,search_repositories",
            "X-MCP-Readonly": "true"
        }
    )

    github_client = FastMCPClient(transport)

    async with MCPAdapter(github_client) as adapter:

        tools = await adapter.list_tools()

        file_tool = next(
            t for t in tools
            if t.name == "get_file_contents"
        )

        print("Discovered tools:", len(tools))

    # Adapter context has now closed.

    print("\nInvoking tool AFTER adapter context closed...")

    result = await file_tool.ainvoke({
        "owner": "Rohit-Verma06",
        "repo": "MultiModal_CRAG",
        "path": "/"
    })

    print("\nRESULT:")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())

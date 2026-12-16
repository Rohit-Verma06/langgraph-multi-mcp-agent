
import asyncio
import os

from dotenv import load_dotenv
from fastmcp import Client as FastMCPClient
from fastmcp.client.transports import StreamableHttpTransport

load_dotenv()


async def main():

    token = os.getenv("GITHUB_TOKEN")

    transport = StreamableHttpTransport(
        url="https://api.githubcopilot.com/mcp/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    async with FastMCPClient(transport) as client:

        print("Protocol:", client.protocol_version)

        # First discover tools so the client learns
        # their input schemas and header annotations.
        tools = await client.list_tools()

        print("\nTools discovered:", len(tools))

        # Now directly invoke GitHub's file-reading tool.
        result = await client.call_tool(
            "get_file_contents",
            {
                "owner": "Rohit-Verma06",
                "repo": "MultiModal_CRAG",
                "path": "/"
            }
        )

        print("\nIs error:", result.is_error)

        print("\nRepository contents:")

        for item in result.content:
            if hasattr(item, "text"):
                print(item.text)


if __name__ == "__main__":
    asyncio.run(main())

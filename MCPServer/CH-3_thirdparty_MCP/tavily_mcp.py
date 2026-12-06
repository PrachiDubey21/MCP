import asyncio
import os
from urllib.parse import quote

from dotenv import load_dotenv
from langchain.mcp import MCPAdapter


# Load API key from .env file
load_dotenv()


async def main():

    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        print("Tavily API key is missing!")
        return

    # Configure Tavily remote MCP server
    config = {
        "mcpServers": {
            "tavily": {
                "url": (
                    "https://mcp.tavily.com/mcp/"
                    f"?tavilyApiKey={quote(api_key)}"
                )
            }
        }
    }

    # Connect to Tavily MCP server
    async with MCPAdapter(config) as client:

        # Get available tools
        tools = await client.list_tools()

        print("Connected to Tavily MCP Server!")
        print("Available tools:")

        for tool in tools:
            print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())

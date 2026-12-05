from langchain.mcp import MCPAdapter
import asyncio


async def main():

    # Configure only the DuckDuckGo MCP server
    config = {
        "mcpServers": {
            "ddg-search": {
                "command": "uvx",
                "args": ["duckduckgo-mcp-server"],
            }
        }
    }

    # Connect to the server
    async with MCPAdapter(config) as client:

        # Discover available tools
        tools = await client.list_tools()

        print("Available tools:")
        for tool in tools:
            print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())

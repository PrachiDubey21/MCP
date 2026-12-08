import asyncio
from fastmcp import Client

from agentic_terminal.server import mcp


async def main():
    print("Starting MCP client...")

    async with Client(mcp) as client:
        print("Connected to Prachi Agentic Terminal!")

        tools = await client.list_tools()

        print("\nAvailable tools:")
        for tool in tools:
            print("-", tool.name)

        print("\nCalling bash tool...")

        result = await client.call_tool(
            "bash",
            {
                "command": "echo Hello from my PyPI package!"
            }
        )

        print("\nTool result:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
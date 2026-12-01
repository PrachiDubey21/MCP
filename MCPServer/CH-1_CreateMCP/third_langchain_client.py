from langchain.mcp import MCPAdapter
import asyncio

async def main():

    # Create an instance of the MCPAdapter
    client = MCPAdapter(
        {
            "mcpServers": {
                "data_fetch_mcp_stdio": {
                    "command": r"C:\Users\Prachi\OneDrive\Desktop\Programs\MCP\MCPServer\.venv\Scripts\python.exe",
                    "args": [r"C:\Users\Prachi\OneDrive\Desktop\Programs\MCP\MCPServer\CH-1_CreateMCP\first_mcpserver_stdio.py"]
                }
            }
        }
    )

    # List the tools
    async with client:
        tools = await client.list_tools()
        print("Available tools:", tools)


if __name__ == "__main__":
    asyncio.run(main())
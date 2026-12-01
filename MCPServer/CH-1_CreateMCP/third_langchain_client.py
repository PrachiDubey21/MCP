from langchain.mcp import MCPAdapter
import asyncio
import os

# Path to the MCP server script
mcp_server_script = os.path.join((os.path.dirname(os.path.abspath(__file__))), "first_mcpserver_stdio.py")

# Path to the Vitual environment
venv_path = os.path.join((os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), ".venv")


async def main():

    # Create an instance of the MCPAdapter
    client = MCPAdapter(
        {
            "mcpServers": {
                "data_fetch_mcp_stdio": {
                    "command": os.path.join(venv_path, "Scripts" , "python.exe"),
                    "args": [str(mcp_server_script)]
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
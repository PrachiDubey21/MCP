
from langchain.mcp import MCPAdapter
import asyncio
from pathlib import Path

# Project root directory
project_root = Path(__file__).resolve().parent.parent

# Path to the STDIO MCP server
mcp_server_script = (
    project_root / "CH-1_CreateMCP" / "first_mcpserver_stdio.py"
)

# Path to the virtual environment's Python executable
venv_python = project_root / ".venv" / "Scripts" / "python.exe"


async def main():

    # Configure both MCP servers
    config = {
        "mcpServers": {
            "data_fetch_mcp_stdio": {
                "command": str(venv_python),
                "args": [str(mcp_server_script)],
            },

            "data_fetch_mcp_http": {
                "url": "http://localhost:8050/mcp",
            },
        }
    }

    # Connect to both servers
    async with MCPAdapter(config) as client:

        # Discover available tools
        tools = await client.list_tools()

        print("Available tools:")
        for tool in tools:
            print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())

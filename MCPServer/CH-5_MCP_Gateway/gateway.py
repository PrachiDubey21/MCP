import os
from fastmcp import FastMCP
from fastmcp.server import create_proxy


# Create the main MCP Gateway
mcp = FastMCP("Prachi MCP Gateway")


@mcp.tool()
async def fetch():
    """Use this tool to fetch data from a source."""
    return {
        "data": "Hello, MCP!"
    }


@mcp.tool()
async def process(path: str):
    """Use this tool to process fetched data."""
    return {
        "processed_data": f"Data has been processed! at path: {path}"
    }


# Get your HTTP authentication token
token = os.getenv("MCP_AUTH_TOKEN")

if not token:
    raise RuntimeError("MCP_AUTH_TOKEN environment variable is missing")


# Create proxy for external MCP servers
proxy = create_proxy(
    {
        "mcpServers": {
            "ddg_mcp": {
                "command": "uvx",
                "args": [
                    "duckduckgo-mcp-server"
                ],
                "transport": "stdio"
            },

            "agentic_terminal_mcp": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "http",
                "headers": {
                    "Authorization": f"Bearer {token}"
                }
            }
        }
    },
    name="Prachi MCP Proxy"
)


# Mount proxy into gateway
mcp.mount(proxy)


# Run gateway using STDIO
if __name__ == "__main__":
    mcp.run(transport="stdio")
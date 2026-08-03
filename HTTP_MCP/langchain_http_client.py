from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio


async def main():
    # Create a MultiServerMCPClient instance
    client = MultiServerMCPClient(


    # MCP Server Config (Json)
    {
        # "data_fetch_mcp_stdio": {
        #     "transport":"stdio",
        #     "command": r"D:\Python\MCP\MCPserver\.venv\Scripts\python.exe",
        #     "args": ["Create_MCP_server/first_MCP_server.py"]

        # },
        "data_fetch_http": {
            "transport":"streamable-http",
            "url": "http://localhost:8050/mcp"

        },


    }
    )

    # List of tools
    tools = await client.get_tools()
    print("Available tools:",tools)


if __name__ == "__main__":
    asyncio.run(main())
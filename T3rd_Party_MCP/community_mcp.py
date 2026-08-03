from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio


async def main():
    # Create a MultiServerMCPClient instance
    client = MultiServerMCPClient(


    # MCP Server Config (Json)
    {
        "data_fetch_mcp_stdio": {
            "transport":"stdio",
            "command": "uvx",
            "args": ["duckduckgo-mcp-server"]

        }


    }
    )

    # List of tools
    tools = await client.get_tools()
    print("Available tools:",tools)


if __name__ == "__main__":
    asyncio.run(main())
import os 
from mcp.client.stdio import stdio_client
from mcp import ClientSession ,StdioServerParameters,client
import asyncio

# path to the MCP server script
server_script_path = os.path.join(os.path.dirname(__file__), "first_MCP_server.py")
print(f"Server script path: {server_script_path}")

# Create  server parameters
server_params = StdioServerParameters(
    command=["python", server_script_path]
)

# Create a client Session
async def main():
    async with stdio_client(server_params) as (read,write):
        # Create a client session
        async with ClientSession(read, write) as session:
            # Call the fetch tool
            fetch_result = await session.call_tool("fetch")
            print(f"Fetch result: {fetch_result}")

            # Call the process tool with the fetched data
            process_result = await session.call_tool("process", fetch_result)
            print(f"Process result: {process_result}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

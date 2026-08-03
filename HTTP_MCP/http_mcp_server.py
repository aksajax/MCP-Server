from fastmcp import FastMCP

mcp = FastMCP()

# create function to handle incoming messages
@mcp.tool()
async def fetch_http():
    '''use this tool to fetch data from a source'''
    return {"data": "Hello from FastMCP!"}

@mcp.tool()
async def process(path:str):
    '''use this tool to process data'''
    return {"processed_data":"Data from path: " + path} 

if __name__ == "__main__":
    # Run the MCP Server Using HTTP Transport
    mcp.run(transport="streamable-http", host="localhost", port=8050)
    
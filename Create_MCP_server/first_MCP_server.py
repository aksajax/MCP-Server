from fastmcp import FastMCP

mcp = FastMCP()

# create function to handle incoming messages
@mcp.tool()
def fetch():
    '''use this tool to fetch data from a source'''
    return {"data": "Hello from FastMCP!"}

@mcp.tool()
def process(data):
    '''use this tool to process data'''
    return {"processed_data": data["data"].upper()} 

if __name__ == "__main__":
    mcp.run(transport="stdio")
from fastmcp import FastMCP

mcp= FastMCP("It is first mcp server")

@mcp.tool
def add(a:float,b:float)->float:
    "Add two numbers and return the same"
    return a+b


if __name__=="__main__":
    mcp.run()
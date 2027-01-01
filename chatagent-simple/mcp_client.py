from fastmcp import Client

async def connect(transport):
    "Connect to MCP Server"
    client= Client(transport)
    print ("MCP Client Connected to Server")
    async with client:
      return client

async def disconnect(client):
    "Close the MCP Connection"
    await client.__aexit__(
        None,
        None,
        None
    )

async def discover_tools(client):
    "Retrieve all tools from the server"
    async with client:
        tools= await client.list_tools()
        return tools

async def execute_tool(client,tool_name,argument=None):
    "Execute the tool"
    async with client:
        if argument is None:
            argument={}
        result= await client.call_tool(
            tool_name,
            argument
        )
        return result

"""
async def main():
    server_path= Path(__file__).with_name("server.py")



    async with stdio_client(server_parameter) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()

            print("Connected to Playwright MCP Server")

            tools= await session.list_tools()

            for tool in tools.tools:
                print(f" {tool.name}")

            result= await session.call_tool(
                "browser_navigate",
                arguments={
                    "url":"https://github.com/krishansehrawat68/krishaiagents"
                }
            )

            for content in result.content:
                if content.type=="text":
                    print(content.text)
"""


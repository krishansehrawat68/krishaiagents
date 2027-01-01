from fastmcp.client import StdioTransport
from mcp_client import (connect,disconnect,discover_tools,execute_tool)

async def sqllite_mcp():
    mcp_client= await connect("sqlite/sqlite_server.py")

    tools= await discover_tools(mcp_client)

    print("\n Available tools")
    for tool in tools:
        print(tool.name)

    result= await execute_tool( mcp_client,
                                "execute_query",
                               {"query":"""
    SELECT *
    FROM users
"""}
                               )
    for content in result.content:
        if content.type== "text":
            print(content.text)

    await disconnect(mcp_client)

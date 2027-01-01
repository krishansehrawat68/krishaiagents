from fastmcp.client import StdioTransport
from mcp_client import (connect,disconnect,discover_tools,execute_tool)

async def excel_mcp():
    excel_server_transport= StdioTransport(
        command="npx",
        args=[
            "-y",
            "@negokaz/excel-mcp-server"
        ],
        env={
            "EXCEL_MCP_PAGING_CELLS_LIMIT":"4000"
        }
    )
    mcp_client= await connect(excel_server_transport)

    tools= await discover_tools(mcp_client)

    print("\n Available Tools: ")
    for tool in tools:
        print(tool.name)

    result= await execute_tool(mcp_client,"excel_write_to_sheet",
                               argument={
                                   "fileAbsolutePath":"C://Users/Sai/source/repos/mcp-server-files/users.xlsx",
                                   "sheetName":"Sheet1",
                                   "newSheet":False,
                                   "range":"A1:B3",
                                   "values":[
                                       ["Name", "Password"],
                                       ["Krishan","krish1234"],
                                       ["Surbhi","surbhi1234"],
                                   ]
                               })

    print("="*50)
    for content in result.content:
        if content.type=="text":
            print(content.text)

    await disconnect(mcp_client)

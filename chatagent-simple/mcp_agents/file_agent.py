from fastmcp.client import StdioTransport
from mcp_client import (connect,disconnect,discover_tools,execute_tool)

async def file_server_mcp():
    """
    restapi_transport= StdioTransport(
            command="npx",
            args=[
                "-y",
                "dkmaker-mcp-rest-api"
            ],
            env={
                "REST_API_URL":"https://rahulshettyacademy.com",
                "HEADER_Accept":"application/json"
            }
        )
    """

    filesystem_transport= StdioTransport(
        command="npx",
        args= [
            "-y",
            "@modelcontextprotocol/server-filesystem",
            "C://Users/Sai/source/repos/mcp-server-files"
        ]
    )
    
    mcp_client= await connect(filesystem_transport)

    tools= await discover_tools(mcp_client)

    print("\n Available Tools: ")
    for tool in tools:
        print(tool.name)

    for i in range(1,25):
          
      result= await execute_tool(mcp_client,"write_file",
                               {
                                "path":f"C:/Users/Sai\source/repos/mcp-server-files/Module{i}/module{i}.txt",
                                "content":"module1"
                               })
    print("="*50)
    for content in result.content:
        if content.type=="text":
            print(content.text)

    await disconnect(mcp_client)

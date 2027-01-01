from fastmcp.client import StdioTransport
from mcp_client import (connect,disconnect,discover_tools,execute_tool)

async def playwright_mcp():
      playwright_parameter= StdioTransport(
          command="npx",
          args= [
              "-y",
              "@playwright/mcp@latest"
          ]
      )
  
      mcp_client= await connect(playwright_parameter)
      
      tools= await discover_tools(mcp_client)
  
      for tool in tools:
         print("\n Available Tools: ")
         print(tool.name)
  
      result= await execute_tool(mcp_client,
                                 "browser_navigate",
                                 argument={"url":"https://github.com/krishansehrawat68/krishaiagents"}
                                 )
      for content in result.content:
         if content.type=="text":
            print(content.text)
        
  
      await disconnect(mcp_client)

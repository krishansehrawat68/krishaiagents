import asyncio
from mcp_agents.excel_agent import excel_mcp
from mcp_agents.file_agent import file_server_mcp

async def main():
    await file_server_mcp()

if __name__=="__main__":
  asyncio.run(main())
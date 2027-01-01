import sqlite3

from fastmcp import FastMCP

mcp= FastMCP("SQLite MCP server")

@mcp.tool()
def execute_query(query:str)->list:
    """Execute the read only sql lite query"""
    if not query.strip().lower().startswith("select"):
        return [{"error":"Only Select queries are allowed"}]
    with sqlite3.connect("sqlite/database.db") as conn:
        cursor= conn.execute(query)
        return cursor.fetchall()

if __name__== "__main__":
    mcp.run()   


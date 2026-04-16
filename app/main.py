from mcp.server.fastmcp import FastMCP
from app.tools.inventory_tools import register_tools

mcp = FastMCP("Inventory MCP Server")

register_tools(mcp)

if __name__ == "__main__":
    print("MCP Server is starting...")
    mcp.run()
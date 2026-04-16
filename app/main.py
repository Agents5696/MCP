from mcp.server.fastmcp import FastMCP
from app.tools.inventory_tools_db import register_tools
from app.database.models import create_inventory_table, seed_data

mcp = FastMCP("Inventory MCP Server")

register_tools(mcp)

create_inventory_table()
seed_data()

if __name__ == "__main__":
    print("MCP Server is starting...")
    mcp.run()
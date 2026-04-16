from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio


async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["-m", "app.main"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Available tools:", tools)

            result = await session.call_tool(
                "get_stock",
                {"product_name": "Samsung SSD"}
            )

            print("Get Stock response:", result)

            result = await session.call_tool(
                "low_inventory_alert",
                {"threshold": 10}
            )

            print("Low Inventory Alert response:", result)

            result = await session.call_tool(
                "update_stock",
                {"product_name": "Dell Laptop", "quantity": 100}
            )

            print("Update Stock response:", result)

            # result = await session.call_tool(
            #     "supplier_lookup",
            #     {"product_name": "Dell Laptop"}
            # )

            # print("Supplier Lookup response:", result)


asyncio.run(main())
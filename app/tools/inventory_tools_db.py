from app.services.inventory_db_services import InventoryService

service = InventoryService()


def register_tools(mcp):

    @mcp.tool()
    def get_stock(product_name: str):
        return service.get_stock(product_name)

    @mcp.tool()
    def low_inventory_alert(threshold: int = 10):
        return service.low_stock(threshold)
    
    @mcp.tool()
    def update_stock(product_name: str, quantity: int):
        return service.update_stock(product_name, quantity)

    @mcp.tool()
    def add_product(sku: str, product_name: str, stock: int, supplier: str, warehouse: str):
        return service.add_product(sku, product_name, stock, supplier, warehouse)
from app.database.inventory_data import inventory


class InventoryService:
    def get_stock(self, product_name: str):
        for item in inventory:
            if item["product_name"].lower() == product_name.lower():
                return item
        return {"error": "Product not found"}

    def low_stock(self, threshold: int):
        return [
            item for item in inventory
            if item["stock"] < threshold
        ]
    def update_stock(self, product_name: str, quantity: int):
        for item in inventory:
            if item["product_name"].lower() == product_name.lower():
                item["stock"] += quantity
                return item
        return {"error": "Product not found"}

    def supplier_lookup(self, product_name: str):
        for item in inventory:
            if item["product_name"].lower() == product_name.lower():
                return {"supplier": item["supplier"]}
        return {"error": "Product not found"}
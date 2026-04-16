from app.services.inventory_service import InventoryService

service=InventoryService()

print(service.get_stock("Dell Laptop"))
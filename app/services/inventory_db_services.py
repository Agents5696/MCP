from app.database.db import get_db_connection


class InventoryService:

    def get_stock(self, product_name: str):
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT sku, product_name, stock, supplier, warehouse
            FROM inventory
            WHERE LOWER(product_name) = LOWER(%s)
        """, (product_name,))

        row = cursor.fetchone()

        cursor.close()
        conn.close()

        if row:
            return {
                "sku": row[0],
                "product_name": row[1],
                "stock": row[2],
                "supplier": row[3],
                "warehouse": row[4]
            }

        return {"error": "Product not found"}

    def update_stock(self, product_name: str, quantity: int):
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE inventory
            SET stock = stock + %s
            WHERE LOWER(product_name) = LOWER(%s)
            RETURNING sku, product_name, stock
        """, (quantity, product_name))

        row = cursor.fetchone()

        conn.commit()
        cursor.close()
        conn.close()

        if row:
            return {
                "message": "Stock updated successfully",
                "product_name": row[1],
                "stock": row[2]
            }

        return {"error": "Product not found"}

    def low_inventory_alert(self, threshold: int = 10):
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT product_name, stock
            FROM inventory
            WHERE stock < %s
        """, (threshold,))

        rows = cursor.fetchall()

        cursor.close()
        conn.close()

        return [
            {
                "product_name": row[0],
                "stock": row[1]
            }
            for row in rows
        ]
    def add_product(self, sku, product_name, stock, supplier, warehouse):
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO inventory
            (sku, product_name, stock, supplier, warehouse)
            VALUES (%s, %s, %s, %s, %s)
        """, (sku, product_name, stock, supplier, warehouse))

        conn.commit()
        cursor.close()
        conn.close()

        return {"message": "Product added successfully"}
from app.database.db import get_db_connection

def create_inventory_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory (
            sku VARCHAR(50) PRIMARY KEY,
            product_name VARCHAR(255),
            stock INTEGER,
            supplier VARCHAR(255),
            warehouse VARCHAR(255)
        )
    ''')
    conn.commit()
    cursor.close()
    conn.close()

def seed_data():
    conn = get_db_connection()
    cursor = conn.cursor()

    sample_data = [
        ("SKU1001", "Dell Laptop", 45, "TechWorld", "Ahmedabad"),
        ("SKU1002", "iPhone 15", 8, "Apple Distributor", "Mumbai"),
        ("SKU1003", "Samsung SSD", 5, "Storage Hub", "Ahmedabad")
    ]

    for item in sample_data:
        cursor.execute("""
            INSERT INTO inventory
            (sku, product_name, stock, supplier, warehouse)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (sku) DO NOTHING
        """, item)

    conn.commit()
    cursor.close()
    conn.close()
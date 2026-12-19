from database_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

product_id = int(input("Product ID: "))
color = input("New Color: ")
size = input("New Size: ")


query = """
UPDATE products
SET color = %s, size = %s
WHERE product_id = %s
"""

cursor.execute(query, (color, size, product_id))
conn.commit()

print("Product Updated!" if cursor.rowcount > 0 else "Product Not Found!")

cursor.close()
conn.close()
from database_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

query = """
UPDATE products
SET discount = %s
WHERE brand = %s
"""

cursor.execute(query, (25, "Roadster"))
conn.commit()

print(cursor.rowcount, "Products Updated!")

cursor.close()
conn.close()

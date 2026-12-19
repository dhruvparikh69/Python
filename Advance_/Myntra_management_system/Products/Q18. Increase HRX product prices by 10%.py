from database_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

query = """
UPDATE products
SET price = price * 1.10
WHERE brand = %s
"""

cursor.execute(query, ("HRX",))
conn.commit()

print(cursor.rowcount, "HRX products updated!")

cursor.close()
conn.close()
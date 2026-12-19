from database_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

query = """
UPDATE customers 
SET city = %s
WHERE city = %s
"""

cursor.execute(query, ("Mumbai", "Pune"))
conn.commit()

print(cursor.rowcount, "Customer records updated!")

cursor.close()
conn.close()
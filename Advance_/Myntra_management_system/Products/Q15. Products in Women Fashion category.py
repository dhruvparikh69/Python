from database_connection import get_connection
conn = get_connection()
cursor = conn.cursor()

query = """
SELECT p.*
FROM products p
JOIN categories c
ON p.category_id = c.category_id
WHERE c.category_name = %s
"""

cursor.execute(query, ("WOMEN Fashion",))
for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()
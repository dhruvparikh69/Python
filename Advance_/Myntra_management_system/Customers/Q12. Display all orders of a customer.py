from database_connection import get_connection
conn = get_connection()
cursor = conn.cursor()

customer_id = int(input("Enter Customer ID: "))

query = """
SELECT * FROM orders
HWERE customer_id = %s
"""

cursor.execute(query, (customer_id,))

for row in cursor.fetchall():
    print(row)
    
cursor.close()
conn.close()


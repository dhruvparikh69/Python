from database_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM orders WHERE order_status = %s",
    ("Delivered",)
)

for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()
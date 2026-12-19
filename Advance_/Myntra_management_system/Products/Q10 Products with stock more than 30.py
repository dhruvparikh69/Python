from database_connection import get_connection
conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM products WHERE stock > %s",
    (30,)
)

for row in cursor .fetchall():
    print(row)

cursor.close()
conn.close()
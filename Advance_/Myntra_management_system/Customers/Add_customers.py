# Register A new customer

from database_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

name = input("Customer Name: ")
email = input("Email: ")
phone = input("Phone: ")
city = input("City: ")

query = """
INSERT INTO customers
(customer_name, email, phone, city)
VALUES (%s,%s,%s,%s)
"""

cursor.execute(query, (name, email, phone, city))
conn.commit()

print("Customer Registered Successfully!")
print("Customer ID:", cursor.lastrowid)

cursor.close()
conn.close()
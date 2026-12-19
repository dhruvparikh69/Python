import mysql.connector
from mysql.connector import Error
from decimal import Decimal
from getpass import getpass
from contextlib import contextmanager

# 1. DATABASE CONFIGURATION

HOST = "localhost"
USER = "root"
DATABASE = "superstore_db"

PASSWORD = getpass("Enter MySQL password: ")

# Password is entered securly when the application starts

def get_connection():
    return mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database=DATABASE,
        autocommit=False
    )


# 2. DATABASE SESSION MANAGEMENT

@contextmanager
def db_session():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        yield conn, cursor
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


# 3. INPUT VALIDATION FUNCTIONS

def get_int(message, minimum=None):

    while True:
        try:
            value = int(input(message))

            if minimum is not None and value < minimum:
                print("Value must be at least", minimum)
                continue

            return value

        except ValueError:
            print("Please enter a valid integer.")


def get_decimal(message, minimum=None, maximum=None):

    while True:
        try:
            value = Decimal(input(message))

            if not value.is_finite():
                print("Please enter a finite number.")
                continue

            if minimum is not None and value < minimum:
                print("Value is too small.")
                continue

            if maximum is not None and value > maximum:
                print("Value is too large.")
                continue

            return value

        except Exception:
            print("Please enter a valid number.")


def get_text(message):

    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty.")


def display_rows(rows):

    if not rows:
        print("No records found.")
        return

    for row in rows:
        print("-" * 65)

        for key, value in row.items():
            print(f"{key}: {value}")


# 4. ORDER TOTAL CALCULATION

def refresh_order_totals(cursor, order_id):

    cursor.execute(
        """
        SELECT COALESCE(SUM(line_total), 0) AS subtotal
        FROM order_items
        WHERE order_id = %s
        """,
        (order_id,)
    )

    subtotal = Decimal(str(cursor.fetchone()["subtotal"]))

    cursor.execute(
        """
        SELECT discount_percent
        FROM orders
        WHERE order_id = %s
        """,
        (order_id,)
    )

    order = cursor.fetchone()

    if order is None:
        raise ValueError("Order does not exist.")

    discount_percent = Decimal(str(order["discount_percent"]))

    discount_amount = (
        subtotal * discount_percent / Decimal("100")
    ).quantize(Decimal("0.01"))

    total_amount = subtotal - discount_amount

    cursor.execute(
        """
        UPDATE orders
        SET subtotal = %s,
            discount_amount = %s,
            total_amount = %s
        WHERE order_id = %s
        """,
        (subtotal, discount_amount, total_amount, order_id)
    )


# Customer CRUD

def add_customer():

    with db_session() as (conn, cursor):

        name = get_text("Customer Name: ")
        email = get_text("Email: ")
        segment = input("Segment: ").strip
        city = input("City: ").strip
        
        cursor.execute(
            """
            INSERT INTO customers
            (customer_name, email, segment, city)
            VALUES (%s, %s, %s, %s)
            """,
            (name, email, segment, city) 
            
        )

        customer_id = cursor.lastrowid

    print("Customer added successfully!")
    print("Customer ID:", customer_id)

def view_customers():

    with db_session() as (conn, cursor):

        cursor.execute(
            "SELECT * FROM customers ORDER BY customer_id"
        )

        rows = cursor.fetchall()

    display_rows(rows)

def update_customers():

    customer_id = get_int("Enter Customer ID: ", 1)

    with db_session() as (conn, cursor):

        cursor.execute(
            "SELECT * FROM customers WHERE customer_id = %s",
            (customer_id,)
        )
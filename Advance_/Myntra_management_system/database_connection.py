import mysql.connector

def get_connection():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="69671806",
        database="myntra_db"
    )

    return conn

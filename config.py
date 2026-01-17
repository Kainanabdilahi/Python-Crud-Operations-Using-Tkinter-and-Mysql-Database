import mysql.connector

def get_db_connection():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",   # or root
            password="",
            database="students"
        )
    except mysql.connector.Error as err:
        print("Database error:", err)
        return None




# db.py
# This file handles MySQL database connection
# Import this in app.py to get DB access

import mysql.connector

def get_connection():
    """
    Returns a fresh MySQL connection.
    Call this function whenever you need to query the DB.
    """
    conn = mysql.connector.connect(
        host="localhost",       # MySQL is running on your PC
        user="root",            # your MySQL username
        password="root", # ← CHANGE THIS to your MySQL password
        database="hostel_db"    # the DB we created in schema.sql
    )
    return conn

# Temporary test — delete after testing
if __name__ == "__main__":
    try:
        conn = get_connection()
        print("✅ MySQL Connected Successfully!")
        conn.close()
    except Exception as e:
        print("❌ Connection Failed:", e)
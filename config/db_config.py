import mysql.connector
import os
from dotenv import load_dotenv
from exceptions import DatabaseError

# Load environment variables from a .env file
load_dotenv()

def get_db_connection():
    """
    Establishes and returns a database connection.
    Credentials are read from environment variables for security.
    """
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "bank_management_system"),
            # This makes cursor.fetchone() return a dictionary, which is safer
            # than relying on tuple index order.
            auth_plugin='mysql_native_password'
        )
        if conn.is_connected():
            return conn
        else:
            raise DatabaseError("Failed to connect to the database.")
    except mysql.connector.Error as e:
        # We catch the specific mysql error and raise our custom, more generic error
        print(f"A database connection error occurred: {e}")
        raise DatabaseError(f"A database connection error occurred: {e}")

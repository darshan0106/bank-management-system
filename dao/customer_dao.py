from typing import List, Optional
from config.db_config import get_db_connection
from models.customer import Customer
from exceptions import DatabaseError
import mysql.connector


class CustomerDAO:
    """Handles all database operations for the Customer entity."""

    def add_customer(self, customer: Customer) -> Optional[Customer]:
        """
        Adds a new customer to the database.
        Returns the created customer object with its new ID and timestamp.
        """
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)  # Use dictionary cursor

            query = """
                INSERT INTO customers (name, age, gender, address, phone_number, email, aadhaar, branch_id) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            params = (
                customer.get_name(), customer.get_age(), customer.get_gender(),
                customer.get_address(), customer.get_phone_number(), customer.get_email(),
                customer.get_aadhaar(), customer.get_branch_id()
            )
            cursor.execute(query, params)

            new_customer_id = cursor.lastrowid  # Get the ID of the new row
            conn.commit()

            return self.get_customer_by_id(new_customer_id)  # Return the full new object

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            raise DatabaseError(f"Error adding customer: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def get_customer_by_id(self, customer_id: int) -> Optional[Customer]:
        """Retrieves a customer by their ID."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)

            query = "SELECT * FROM customers WHERE customer_id = %s"
            cursor.execute(query, (customer_id,))
            row = cursor.fetchone()

            if row:
                return Customer(**row)  # Unpack the dictionary into the constructor
            return None

        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting customer by ID: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def get_all_customers(self) -> List[Customer]:
        """Retrieves all customers from the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)

            query = "SELECT * FROM customers"
            cursor.execute(query)
            rows = cursor.fetchall()

            return [Customer(**row) for row in rows]

        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting all customers: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def update_customer(self, customer: Customer) -> bool:
        """Updates an existing customer's details in the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            query = """
                UPDATE customers 
                SET name = %s, address = %s, phone_number = %s, email = %s
                WHERE customer_id = %s
            """
            params = (
                customer.get_name(), customer.get_address(),
                customer.get_phone_number(), customer.get_email(),
                customer.get_customer_id()
            )
            cursor.execute(query, params)
            conn.commit()

            return cursor.rowcount > 0  # Returns True if a row was updated

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            raise DatabaseError(f"Error updating customer: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def delete_customer(self, customer_id: int) -> bool:
        """Deletes a customer from the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            # Note: In a real system, you might set a status to 'inactive'
            # instead of deleting, to preserve transaction history.
            query = "DELETE FROM customers WHERE customer_id = %s"
            cursor.execute(query, (customer_id,))
            conn.commit()

            return cursor.rowcount > 0

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            raise DatabaseError(f"Error deleting customer: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()
from typing import List, Optional
from config.db_config import get_db_connection
from models.transaction import Transaction
from exceptions import DatabaseError
import mysql.connector

class TransactionDAO:
    """Handles all database operations for the Transaction entity."""

    def add_transaction(self, transaction: Transaction) -> Optional[Transaction]:
        """Logs a new transaction in the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = """
                INSERT INTO transactions (account_id, transaction_type, amount, receiver_account_id)
                VALUES (%s, %s, %s, %s)
            """
            params = (
                transaction.get_account_id(),
                transaction.get_transaction_type(),
                transaction.get_amount(),
                transaction.get_receiver_account_id()
            )
            cursor.execute(query, params)
            new_id = cursor.lastrowid
            conn.commit()

            return self.get_transaction_by_id(new_id)

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            raise DatabaseError(f"Error adding transaction: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def get_transaction_by_id(self, transaction_id: int) -> Optional[Transaction]:
        """Retrieves a single transaction by its ID."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM transactions WHERE transaction_id = %s"
            cursor.execute(query, (transaction_id,))
            row = cursor.fetchone()
            return Transaction(**row) if row else None
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting transaction by ID: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()

    def get_transactions_by_account_id(self, account_id: int) -> List[Transaction]:
        """Retrieves all transactions for a specific account."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM transactions WHERE account_id = %s OR receiver_account_id = %s ORDER BY transaction_date DESC"
            cursor.execute(query, (account_id, account_id))
            rows = cursor.fetchall()
            return [Transaction(**row) for row in rows]
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting transactions by account: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()
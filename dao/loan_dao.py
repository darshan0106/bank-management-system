from typing import List, Optional
from config.db_config import get_db_connection
from models.loan import Loan
from exceptions import DatabaseError
import mysql.connector

class LoanDAO:
    """Handles all database operations for the Loan entity."""

    def add_loan(self, loan: Loan) -> Optional[Loan]:
        """Adds a new loan application to the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = """
                INSERT INTO loans (customer_id, loan_type, loan_amount, interest_rate, loan_term, status, branch_id, employee_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            params = (
                loan.get_customer_id(), loan.get_loan_type(), loan.get_loan_amount(),
                loan.get_interest_rate(), loan.get_loan_term(), loan.get_status(),
                loan.get_branch_id(), loan.get_employee_id()
            )
            cursor.execute(query, params)
            new_id = cursor.lastrowid
            conn.commit()
            return self.get_loan_by_id(new_id)
        except mysql.connector.Error as e:
            if conn: conn.rollback()
            raise DatabaseError(f"Error adding loan: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_loan_by_id(self, loan_id: int) -> Optional[Loan]:
        """Retrieves a loan by its ID."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM loans WHERE loan_id = %s"
            cursor.execute(query, (loan_id,))
            row = cursor.fetchone()
            return Loan(**row) if row else None
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting loan by ID: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_loans_by_status(self, status: str) -> List[Loan]:
        """Retrieves all loans with a specific status (e.g., 'pending')."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM loans WHERE status = %s"
            cursor.execute(query, (status,))
            rows = cursor.fetchall()
            return [Loan(**row) for row in rows]
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting loans by status: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def update_loan_status(self, loan_id: int, new_status: str) -> bool:
        """Updates the status of a loan (e.g., 'approved', 'rejected')."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "UPDATE loans SET status = %s WHERE loan_id = %s"
            cursor.execute(query, (new_status, loan_id))
            conn.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            if conn: conn.rollback()
            raise DatabaseError(f"Error updating loan status: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()
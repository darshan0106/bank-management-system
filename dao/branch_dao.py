from typing import List, Optional
from config.db_config import get_db_connection
from models.branch import Branch
from exceptions import DatabaseError
import mysql.connector

class BranchDAO:
    """Handles all database operations for the Branch entity."""

    def add_branch(self, branch: Branch) -> Optional[Branch]:
        """Adds a new branch to the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = """
                INSERT INTO branches (bank_id, branch_name, branch_address, branch_code, contact_number, email, manager_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            params = (
                branch.get_bank_id(), branch.get_branch_name(), branch.get_branch_address(),
                branch.get_branch_code(), branch.get_contact_number(), branch.get_email(), branch.get_manager_id()
            )
            cursor.execute(query, params)
            new_id = cursor.lastrowid
            conn.commit()
            return self.get_branch_by_id(new_id)
        except mysql.connector.Error as e:
            if conn: conn.rollback()
            raise DatabaseError(f"Error adding branch: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_branch_by_id(self, branch_id: int) -> Optional[Branch]:
        """Retrieves a branch by its ID."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM branches WHERE branch_id = %s"
            cursor.execute(query, (branch_id,))
            row = cursor.fetchone()
            return Branch(**row) if row else None
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting branch by ID: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_all_branches(self) -> List[Branch]:
        """Retrieves all branches."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            query = "SELECT * FROM branches"
            cursor.execute(query)
            rows = cursor.fetchall()
            return [Branch(**row) for row in rows]
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting all branches: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()
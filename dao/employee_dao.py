from typing import Optional
from config.db_config import get_db_connection
from models.employee import Employee
from exceptions import DatabaseError
import mysql.connector


class EmployeeDAO:
    """Handles DB operations for Employees, which involves the admins and employees tables."""

    def add_employee(self, employee: Employee) -> Optional[Employee]:
        """Adds a new employee, creating records in both admins and employees tables."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            conn.start_transaction()

            # Step 1: Insert into the parent 'admins' table
            admin_query = """
                INSERT INTO admins (username, password_hash, email, phone_number, branch_id)
                VALUES (%s, %s, %s, %s, %s)
            """
            admin_params = (
                employee.get_username(), employee.get_password_hash(), employee.get_email(),
                employee.get_phone_number(), employee.get_branch_id()
            )
            cursor.execute(admin_query, admin_params)
            admin_id = cursor.lastrowid

            # Step 2: Insert into the 'employees' table
            emp_query = """
                INSERT INTO employees (admin_id, role, salary, hire_date)
                VALUES (%s, %s, %s, %s)
            """
            emp_params = (admin_id, employee.get_role(), employee.get_salary(), employee.get_hire_date())
            cursor.execute(emp_query, emp_params)

            conn.commit()
            return self.get_employee_by_admin_id(admin_id)

        except mysql.connector.Error as e:
            if conn: conn.rollback()
            raise DatabaseError(f"Error adding employee: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_employee_by_username(self, username: str) -> Optional[Employee]:
        """Retrieves an employee by their username for login."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            # --- FIX IS HERE: Explicitly list columns instead of using a.* ---
            query = """
                SELECT 
                    a.admin_id, a.username, a.password_hash, a.email, a.phone_number, a.branch_id,
                    e.employee_id, e.role, e.salary, e.hire_date
                FROM admins a
                JOIN employees e ON a.admin_id = e.admin_id
                WHERE a.username = %s
            """
            cursor.execute(query, (username,))
            row = cursor.fetchone()
            return Employee(**row) if row else None
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting employee by username: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_employee_by_admin_id(self, admin_id: int) -> Optional[Employee]:
        """Retrieves an employee by their admin_id."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            # --- FIX IS HERE: Explicitly list columns instead of using a.* ---
            query = """
                SELECT 
                    a.admin_id, a.username, a.password_hash, a.email, a.phone_number, a.branch_id,
                    e.employee_id, e.role, e.salary, e.hire_date
                FROM admins a
                JOIN employees e ON a.admin_id = e.admin_id
                WHERE a.admin_id = %s
            """
            cursor.execute(query, (admin_id,))
            row = cursor.fetchone()
            return Employee(**row) if row else None
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting employee by admin_id: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()
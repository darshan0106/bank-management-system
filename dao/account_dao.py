from typing import List, Optional
from config.db_config import get_db_connection
from models.account import Account
from models.savingsAccount import SavingsAccount
from models.currentAccount import CurrentAccount
from models.fixedDeposit import FixedDepositAccount
from exceptions import DatabaseError
import mysql.connector

class AccountDAO:
    # ... all other methods (add_account, get_account_by_id, etc.) remain the same ...

    def _create_account_from_row(self, row: dict) -> Optional[Account]:
        """Factory function to create the correct account object from a DB row."""
        if not row: return None
        account_type = row.get('account_type')
        args = {
            'account_id': row.get('account_id'), 'customer_id': row.get('customer_id'),
            'branch_id': row.get('branch_id'), 'balance': row.get('balance'), 'status': row.get('status')
        }
        if account_type == 'Savings':
            args['interest_rate'] = row.get('interest_rate')
            return SavingsAccount(**args)
        elif account_type == 'Current':
            args['overdraft_limit'] = row.get('overdraft_limit')
            return CurrentAccount(**args)
        elif account_type == 'Fixed Deposit':
            args['maturity_date'] = row.get('maturity_date')
            return FixedDepositAccount(**args)
        return None

    def add_account(self, account: Account) -> Optional[Account]:
        """Adds a new account to the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = """
                INSERT INTO accounts (customer_id, branch_id, account_type, balance, status, 
                                      interest_rate, overdraft_limit, maturity_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            interest_rate = getattr(account, 'get_interest_rate', lambda: None)()
            overdraft_limit = getattr(account, 'get_overdraft_limit', lambda: None)()
            maturity_date = getattr(account, 'get_maturity_date', lambda: None)()
            params = (
                account.get_customer_id(), account.get_branch_id(), account.get_account_type(),
                account.get_balance(), account.get_status(), interest_rate,
                overdraft_limit, maturity_date
            )
            cursor.execute(query, params)
            new_id = cursor.lastrowid
            conn.commit()
            return self.get_account_by_id(new_id)
        except mysql.connector.Error as e:
            if conn: conn.rollback()
            raise DatabaseError(f"Error adding account: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_account_by_id(self, account_id: int) -> Optional[Account]:
        """Retrieves a single account by its ID."""
        conn = None
        try:
            conn = get_db_connection()
            query = "SELECT * FROM accounts WHERE account_id = %s"
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, (account_id,))
            row = cursor.fetchone()
            return self._create_account_from_row(row)
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting account by ID: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def get_accounts_by_customer_id(self, customer_id: int) -> List[Account]:
        """Retrieves all accounts belonging to a specific customer."""
        conn = None
        try:
            conn = get_db_connection()
            query = "SELECT * FROM accounts WHERE customer_id = %s"
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, (customer_id,))
            rows = cursor.fetchall()
            return [self._create_account_from_row(row) for row in rows if row]
        except mysql.connector.Error as e:
            raise DatabaseError(f"Error getting accounts by customer: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def update_account(self, account: Account) -> bool:
        """Updates an account's balance and status."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "UPDATE accounts SET balance = %s, status = %s WHERE account_id = %s"
            params = (account.get_balance(), account.get_status(), account.get_account_id())
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            if conn: conn.rollback()
            raise DatabaseError(f"Error updating account: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    def delete_account(self, account_id: int) -> bool:
        """Deletes an account from the database."""
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "DELETE FROM accounts WHERE account_id = %s"
            cursor.execute(query, (account_id,))
            conn.commit()
            return cursor.rowcount > 0
        except mysql.connector.Error as e:
            if conn: conn.rollback()
            raise DatabaseError(f"Error deleting account: {e}")
        finally:
            if conn and conn.is_connected(): conn.close()

    # --- NEW METHOD FOR ATOMIC TRANSFERS ---
    def execute_transfer_transaction(self, from_account_id: int, to_account_id: int, amount: float) -> bool:
        """
        Executes a fund transfer between two accounts within a single database transaction.
        This ensures atomicity: either both updates succeed, or both fail.
        """
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            conn.start_transaction()

            # Step 1: Debit the sender's account
            debit_query = "UPDATE accounts SET balance = balance - %s WHERE account_id = %s"
            cursor.execute(debit_query, (amount, from_account_id))

            # Step 2: Credit the receiver's account
            credit_query = "UPDATE accounts SET balance = balance + %s WHERE account_id = %s"
            cursor.execute(credit_query, (amount, to_account_id))

            conn.commit()
            return True

        except mysql.connector.Error as e:
            if conn:
                conn.rollback()
            raise DatabaseError(f"Error executing transfer transaction: {e}")
        finally:
            if conn and conn.is_connected():
                conn.close()
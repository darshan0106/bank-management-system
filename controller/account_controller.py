from typing import List, Optional
from datetime import date
from dao.account_dao import AccountDAO
from dao.transaction_dao import TransactionDAO
from models.account import Account
from models.savingsAccount import SavingsAccount
from models.currentAccount import CurrentAccount
from models.fixedDeposit import FixedDepositAccount
from models.transaction import Transaction
from exceptions import InsufficientFundsError


class AccountController:
    """Handles all business logic for accounts and transactions."""

    def __init__(self):
        self.account_dao = AccountDAO()
        self.transaction_dao = TransactionDAO()

    def create_savings_account(self, customer_id: int, branch_id: int, initial_balance: float,
                               interest_rate: float) -> Optional[Account]:
        """Creates a new savings account."""
        account = SavingsAccount(
            account_id=None, customer_id=customer_id, branch_id=branch_id,
            balance=initial_balance, status="active", interest_rate=interest_rate
        )
        return self.account_dao.add_account(account)

    def create_current_account(self, customer_id: int, branch_id: int, initial_balance: float,
                               overdraft_limit: float) -> Optional[Account]:
        """Creates a new current account."""
        account = CurrentAccount(
            account_id=None, customer_id=customer_id, branch_id=branch_id,
            balance=initial_balance, status="active", overdraft_limit=overdraft_limit
        )
        return self.account_dao.add_account(account)

    def deposit(self, account_id: int, amount: float) -> Optional[Account]:
        """Deposits money into an account."""
        account = self.account_dao.get_account_by_id(account_id)
        if not account:
            return None

        account.deposit(amount)  # Model handles the balance change
        self.account_dao.update_account(account)  # DAO persists the change

        # Log the transaction
        self.transaction_dao.add_transaction(Transaction(
            transaction_id=None, account_id=account_id, transaction_type='deposit',
            amount=amount, transaction_date=None
        ))

        return account

    def withdraw(self, account_id: int, amount: float) -> Optional[Account]:
        """Withdraws money from an account."""
        account = self.account_dao.get_account_by_id(account_id)
        if not account:
            return None

        # The model will raise InsufficientFundsError if rules are violated
        account.withdraw(amount)
        self.account_dao.update_account(account)

        # Log the transaction
        self.transaction_dao.add_transaction(Transaction(
            transaction_id=None, account_id=account_id, transaction_type='withdrawal',
            amount=amount, transaction_date=None
        ))

        return account

    def transfer_funds(self, from_account_id: int, to_account_id: int, amount: float) -> bool:
        """Transfers funds between two accounts."""
        if from_account_id == to_account_id:
            raise ValueError("Cannot transfer funds to the same account.")

        from_account = self.account_dao.get_account_by_id(from_account_id)
        to_account = self.account_dao.get_account_by_id(to_account_id)

        if not from_account or not to_account:
            raise ValueError("One or both accounts not found.")

        # Check for sufficient funds before attempting the database transaction
        if from_account.get_balance() < amount:
            # For CurrentAccount, this check is slightly different, but for simplicity we use get_balance()
            # A more complex check would involve the model's withdrawal logic.
            if not isinstance(from_account, CurrentAccount) or amount > (
                    from_account.get_balance() + from_account.get_overdraft_limit()):
                raise InsufficientFundsError("Insufficient funds for transfer.")

        # Use the atomic DAO method
        success = self.account_dao.execute_transfer_transaction(from_account_id, to_account_id, amount)

        if success:
            # Log two separate transactions
            self.transaction_dao.add_transaction(Transaction(
                transaction_id=None, account_id=from_account_id, transaction_type='transfer_out',
                amount=amount, transaction_date=None, receiver_account_id=to_account_id
            ))
            self.transaction_dao.add_transaction(Transaction(
                transaction_id=None, account_id=to_account_id, transaction_type='transfer_in',
                amount=amount, transaction_date=None, receiver_account_id=from_account_id
            ))
        return success

    def get_account_details(self, account_id: int) -> Optional[Account]:
        """Gets details for a single account."""
        return self.account_dao.get_account_by_id(account_id)

    def get_account_transactions(self, account_id: int) -> List[Transaction]:
        """Gets the transaction history for an account."""
        return self.transaction_dao.get_transactions_by_account_id(account_id)
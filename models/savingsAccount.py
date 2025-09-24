from models.account import Account
from typing import List, Optional
from exceptions import InsufficientFundsError


class SavingsAccount(Account):
    """Represents a savings account with an interest rate."""

    def __init__(self, account_id: Optional[int], customer_id: int, branch_id: int,
                 balance: float, status: str, interest_rate: float):
        super().__init__(account_id, customer_id, branch_id, balance, status, ac_type="Savings")
        self.__interest_rate = float(interest_rate)

    def calculate_interest(self) -> float:
        """Calculates and returns the interest for the current balance."""
        return self.get_balance() * (self.__interest_rate / 100)

    def withdraw(self, amount: float):
        """Withdraws funds if the balance is sufficient."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.get_balance():
            raise InsufficientFundsError("Insufficient balance for this withdrawal.")

        new_balance = self.get_balance() - amount
        self._set_balance(new_balance)

    # --- Getter ---
    def get_interest_rate(self) -> float:
        return self.__interest_rate

    # --- Setter ---
    def set_interest_rate(self, interest_rate: float):
        self.__interest_rate = interest_rate
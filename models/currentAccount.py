from models.account import Account
from exceptions import InsufficientFundsError
from typing import Optional


class CurrentAccount(Account):
    """Represents a current account with an overdraft limit."""

    def __init__(self, account_id: Optional[int], customer_id: int, branch_id: int,
                 balance: float, status: str, overdraft_limit: float):
        super().__init__(account_id, customer_id, branch_id, balance, status, ac_type="Current")
        self.__overdraft_limit = float(overdraft_limit)

    def withdraw(self, amount: float):
        """Withdraws funds, allowing for use of the overdraft limit."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > (self.get_balance() + self.__overdraft_limit):
            raise InsufficientFundsError("Withdrawal amount exceeds balance and overdraft limit.")

        new_balance = self.get_balance() - amount
        self._set_balance(+new_balance)

    # --- Getter ---
    def get_overdraft_limit(self) -> float:
        return self.__overdraft_limit

    # --- Setter ---
    def set_overdraft_limit(self, limit: float):
        self.__overdraft_limit = limit
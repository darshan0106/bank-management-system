from datetime import date
from models.account import Account
from exceptions import PrematureWithdrawalError
from typing import Optional

class FixedDepositAccount(Account):
    """Represents a fixed deposit account with a maturity date."""

    def __init__(self, account_id: Optional[int], customer_id: int, branch_id: int,
                 balance: float, status: str, maturity_date: date):
        super().__init__(account_id, customer_id, branch_id, balance, status, ac_type="Fixed Deposit")
        self.__maturity_date = maturity_date

    def withdraw(self, amount: float):
        """
        Prevents withdrawal before the maturity date.
        A real app might have penalties; here we just forbid it.
        """
        if date.today() < self.__maturity_date:
            raise PrematureWithdrawalError(
                f"Withdrawal not allowed before maturity date: {self.__maturity_date.strftime('%Y-%m-%d')}")

        # If mature, allow withdrawal (e.g., closing the account)
        current_balance = self.get_balance()
        if amount != current_balance:
            raise ValueError("For FD accounts, the full balance must be withdrawn upon maturity.")
        self._set_balance(0)

    # --- Getter ---
    def get_maturity_date(self) -> date:
        return self.__maturity_date
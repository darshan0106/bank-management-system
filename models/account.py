from abc import ABC, abstractmethod
from typing import Optional

class Account(ABC):
    """Abstract base class for all account types."""

    def __init__(self, account_id: Optional[int], customer_id: int, branch_id: int,
                 balance: float, status: str, ac_type: str):
        self.__account_id = account_id
        self.__customer_id = customer_id
        self.__branch_id = branch_id
        self.__balance = float(balance)
        self.__status = status
        self.__account_type = ac_type

    def __str__(self) -> str:
        return (f"[Account ID: {self.__account_id}] Type: {self.__account_type}, "
                f"Balance: {self.__balance:.2f}, Status: {self.__status}")

    @abstractmethod
    def withdraw(self, amount: float):
        """Abstract method for withdrawing funds. Logic is specific to child classes."""
        pass

    def deposit(self, amount: float):
        """
        Adds a specified amount to the account balance.
        This logic is common to all account types.
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount

    # --- Getters ---
    def get_account_id(self) -> Optional[int]:
        return self.__account_id

    def get_customer_id(self) -> int:
        return self.__customer_id

    def get_branch_id(self) -> int:
        return self.__branch_id

    def get_balance(self) -> float:
        return self.__balance

    def get_status(self) -> str:
        return self.__status

    def get_account_type(self) -> str:
        return self.__account_type

    # --- Setters ---
    def set_status(self, status: str):
        self.__status = status

    # --- Protected Setter for Child Classes ---
    def _set_balance(self, new_balance: float):
        """Allows child classes to update the balance after transactions."""
        self.__balance = new_balance
from datetime import datetime
from typing import Optional


class Loan:
    """Represents an immutable loan record."""

    def __init__(self, loan_id: Optional[int], customer_id: int, loan_type: str,
                 loan_amount: float, interest_rate: float, loan_term: int,
                 status: str, created_at: Optional[datetime], branch_id: int, employee_id: int):
        self.__loan_id = loan_id
        self.__customer_id = customer_id
        self.__loan_type = loan_type
        self.__loan_amount = float(loan_amount)
        self.__interest_rate = float(interest_rate)
        self.__loan_term = loan_term  # In months
        self.__status = status
        self.__created_at = created_at
        self.__branch_id = branch_id
        self.__employee_id = employee_id

    def __str__(self) -> str:
        return (f"[Loan ID: {self.__loan_id}] Amount: {self.__loan_amount:.2f}, "
                f"Type: {self.__loan_type}, Status: {self.__status}")

    # --- Getters ---
    def get_loan_id(self) -> Optional[int]:
        return self.__loan_id

    def get_customer_id(self) -> int:
        return self.__customer_id

    def get_loan_type(self) -> str:
        return self.__loan_type

    def get_loan_amount(self) -> float:
        return self.__loan_amount

    def get_interest_rate(self) -> float:
        return self.__interest_rate

    def get_loan_term(self) -> int:
        return self.__loan_term

    def get_status(self) -> str:
        return self.__status

    def get_created_at(self) -> Optional[datetime]:
        return self.__created_at

    def get_branch_id(self) -> int:
        return self.__branch_id

    def get_employee_id(self) -> int:
        return self.__employee_id

    # --- Setter ---
    def set_status(self, status: str):
        """Status is the only mutable field, changed by an admin/manager."""
        self.__status = status
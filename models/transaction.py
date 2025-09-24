from datetime import datetime
from typing import Optional

class Transaction:
    """Represents an immutable financial transaction record."""

    def __init__(self, transaction_id: Optional[int], account_id: int, transaction_type: str,
                 amount: float, transaction_date: Optional[datetime], receiver_account_id: Optional[int] = None):
        self.__transaction_id = transaction_id
        self.__account_id = account_id
        self.__transaction_type = transaction_type
        self.__amount = float(amount)
        self.__transaction_date = transaction_date
        self.__receiver_account_id = receiver_account_id

    def __str__(self) -> str:
        date_str = self.__transaction_date.strftime('%Y-%m-%d %H:%M:%S') if self.__transaction_date else "N/A"
        base_str = (f"[TXN ID: {self.__transaction_id}] Type: {self.__transaction_type}, "
                    f"Amount: {self.__amount:.2f}, Date: {date_str}")
        if self.__receiver_account_id:
            base_str += f", To Account: {self.__receiver_account_id}"
        return base_str

    # --- Getters Only (to enforce immutability) ---
    def get_transaction_id(self) -> Optional[int]:
        return self.__transaction_id

    def get_account_id(self) -> int:
        return self.__account_id

    def get_transaction_type(self) -> str:
        return self.__transaction_type

    def get_amount(self) -> float:
        return self.__amount

    def get_transaction_date(self) -> Optional[datetime]:
        return self.__transaction_date

    def get_receiver_account_id(self) -> Optional[int]:
        return self.__receiver_account_id
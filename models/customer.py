from datetime import datetime
from typing import List, Optional

class Customer:
    """Represents a customer of the bank."""

    def __init__(self, customer_id: Optional[int], name: str, age: int, gender: str,
                 address: str, phone_number: str, email: str, aadhaar: str,
                 branch_id: int, created_at: Optional[datetime], accounts: List = None):
        self.__customer_id = customer_id
        self.__name = name
        self.__age = age
        self.__gender = gender
        self.__address = address
        self.__phone_number = phone_number
        self.__email = email
        self.__aadhaar = aadhaar
        self.__branch_id = branch_id
        self.__created_at = created_at
        self.__accounts = accounts if accounts is not None else []

    def __str__(self) -> str:
        return (f"[Customer ID: {self.__customer_id}] Name: {self.__name}, "
                f"Email: {self.__email}, Phone: {self.__phone_number}")

    # --- Getters ---
    def get_customer_id(self) -> Optional[int]:
        return self.__customer_id

    def get_name(self) -> str:
        return self.__name

    def get_age(self) -> int:
        return self.__age

    def get_gender(self) -> str:
        return self.__gender

    def get_address(self) -> str:
        return self.__address

    def get_phone_number(self) -> str:
        return self.__phone_number

    def get_email(self) -> str:
        return self.__email

    def get_aadhaar(self) -> str:
        return self.__aadhaar

    def get_branch_id(self) -> int:
        return self.__branch_id

    def get_created_at(self) -> Optional[datetime]:
        return self.__created_at

    def get_accounts(self) -> List:
        return self.__accounts[:] # Return a copy

    # --- Setters for mutable fields ---
    def set_name(self, name: str):
        self.__name = name

    def set_address(self, address: str):
        self.__address = address

    def set_phone_number(self, phone_number: str):
        self.__phone_number = phone_number

    def set_email(self, email: str):
        self.__email = email
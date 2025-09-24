from typing import Optional

class Branch:
    """Represents a bank branch."""

    def __init__(self, branch_id: Optional[int], bank_id: int, branch_name: str,
                 branch_address: str, branch_code: str, contact_number: str,
                 email: str, manager_id: Optional[int]):
        self.__branch_id = branch_id
        self.__bank_id = bank_id
        self.__branch_name = branch_name
        self.__branch_address = branch_address
        self.__branch_code = branch_code
        self.__contact_number = contact_number
        self.__email = email
        self.__manager_id = manager_id

    def __str__(self) -> str:
        return (f"[Branch ID: {self.__branch_id}] Name: {self.__branch_name}, "
                f"Code: {self.__branch_code}, Manager ID: {self.__manager_id}")

    # --- Getters ---
    def get_branch_id(self) -> Optional[int]:
        return self.__branch_id

    def get_bank_id(self) -> int:
        return self.__bank_id

    def get_branch_name(self) -> str:
        return self.__branch_name

    def get_branch_address(self) -> str:
        return self.__branch_address

    def get_branch_code(self) -> str:
        return self.__branch_code

    def get_contact_number(self) -> str:
        return self.__contact_number

    def get_email(self) -> str:
        return self.__email

    def get_manager_id(self) -> Optional[int]:
        return self.__manager_id

    # --- Setters ---
    def set_branch_name(self, name: str):
        self.__branch_name = name

    def set_branch_address(self, address: str):
        self.__branch_address = address

    def set_branch_code(self, branch_code: str):
        self.__branch_code = branch_code

    def set_contact_number(self, number: str):
        self.__contact_number = number

    def set_email(self, email: str):
        self.__email = email

    def set_manager_id(self, manager_id: Optional[int]):
        self.__manager_id = manager_id
from typing import Optional

class Admin:
    """Represents an admin or employee user. Serves as a base class for Employee."""

    def __init__(self, admin_id: Optional[int], username: str, password_hash: str,
                 email: str, phone_number: str, branch_id: int):
        self.__admin_id = admin_id
        self.__username = username
        self.__password_hash = password_hash # Storing plain passwords is a security risk
        self.__email = email
        self.__phone_number = phone_number
        self.__branch_id = branch_id

    def __str__(self) -> str:
        return f"[Admin ID: {self.__admin_id}] Username: {self.__username}, Email: {self.__email}"

    # --- Getters ---
    def get_id(self) -> Optional[int]:
        return self.__admin_id

    def get_username(self) -> str:
        return self.__username

    def get_password_hash(self) -> str:
        return self.__password_hash

    def get_email(self) -> str:
        return self.__email

    def get_phone_number(self) -> str:
        return self.__phone_number

    def get_branch_id(self) -> int:
        return self.__branch_id

    # --- Setters ---
    def set_username(self, username: str):
        self.__username = username

    def set_password_hash(self, password_hash: str):
        self.__password_hash = password_hash

    def set_email(self, email: str):
        self.__email = email

    def set_phone_number(self, number: str):
        self.__phone_number = number

    def set_branch_id(self, branch_id: int):
        self.__branch_id = branch_id
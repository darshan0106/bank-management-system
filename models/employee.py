from datetime import date
from typing import Optional
from models.admin import Admin

class Employee(Admin):
    """Represents an employee, inheriting from Admin."""

    def __init__(self, admin_id: Optional[int], username: str, password_hash: str,
                 email: str, phone_number: str, branch_id: int,
                 employee_id: Optional[int], role: str, salary: float, hire_date: date):
        super().__init__(admin_id, username, password_hash, email, phone_number, branch_id)
        self.__employee_id = employee_id
        self.__role = role
        self.__salary = float(salary)
        self.__hire_date = hire_date

    def __str__(self) -> str:
        return (f"[Employee ID: {self.__employee_id}] Name: {self.get_username()}, "
                f"Role: {self.__role}")

    # --- Getters ---
    def get_employee_id(self) -> Optional[int]:
        return self.__employee_id

    def get_role(self) -> str:
        return self.__role

    def get_salary(self) -> float:
        return self.__salary

    def get_hire_date(self) -> date:
        return self.__hire_date

    # --- Setters ---
    def set_role(self, role: str):
        self.__role = role

    def set_salary(self, salary: float):
        self.__salary = salary
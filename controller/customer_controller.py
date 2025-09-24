from typing import List, Optional
from datetime import datetime
from dao.customer_dao import CustomerDAO
from models.customer import Customer


class CustomerController:
    """Handles all business logic related to customers."""

    def __init__(self):
        self.customer_dao = CustomerDAO()

    def add_customer(self, name: str, age: int, gender: str, address: str,
                     phone_number: str, email: str, aadhaar: str, branch_id: int) -> Optional[Customer]:
        """Creates a new customer."""
        # customer_id and created_at are handled by the DB.
        customer = Customer(
            customer_id=None, name=name, age=age, gender=gender, address=address,
            phone_number=phone_number, email=email, aadhaar=aadhaar,
            branch_id=branch_id, created_at=None
        )
        return self.customer_dao.add_customer(customer)

    def find_customer_by_id(self, customer_id: int) -> Optional[Customer]:
        """Finds a single customer by their ID."""
        return self.customer_dao.get_customer_by_id(customer_id)

    def find_all_customers(self) -> List[Customer]:
        """Returns a list of all customers."""
        return self.customer_dao.get_all_customers()

    def update_customer_details(self, customer_id: int, new_name: str, new_address: str,
                                new_phone: str, new_email: str) -> bool:
        """Updates a customer's mutable details."""
        customer = self.find_customer_by_id(customer_id)
        if not customer:
            return False

        customer.set_name(new_name)
        customer.set_address(new_address)
        customer.set_phone_number(new_phone)
        customer.set_email(new_email)

        return self.customer_dao.update_customer(customer)

    def delete_customer(self, customer_id: int) -> bool:
        """Deletes a customer."""
        return self.customer_dao.delete_customer(customer_id)
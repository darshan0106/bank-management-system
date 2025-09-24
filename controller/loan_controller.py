from typing import List, Optional
from dao.loan_dao import LoanDAO
from models.loan import Loan
from models.employee import Employee
from exceptions import InvalidLoanApproverError


class LoanController:
    """Handles business logic for loans."""

    def __init__(self):
        self.loan_dao = LoanDAO()

    def apply_for_loan(self, customer_id: int, loan_type: str, amount: float, interest_rate: float,
                       term: int, branch_id: int, employee_id: int) -> Optional[Loan]:
        """Creates a new loan application."""
        loan = Loan(
            loan_id=None, customer_id=customer_id, loan_type=loan_type,
            loan_amount=amount, interest_rate=interest_rate, loan_term=term,
            status='pending', created_at=None, branch_id=branch_id, employee_id=employee_id
        )
        return self.loan_dao.add_loan(loan)

    def get_pending_loans(self) -> List[Loan]:
        """Retrieves all loans with a 'pending' status."""
        return self.loan_dao.get_loans_by_status('pending')

    def process_loan_request(self, loan_id: int, new_status: str, approver: Employee) -> bool:
        """
        Approves or rejects a loan.
        Only employees with the 'Manager' role can do this.
        """
        if approver.get_role().lower() != 'manager':
            raise InvalidLoanApproverError("Only managers can approve or reject loans.")

        if new_status not in ['approved', 'rejected']:
            raise ValueError("Invalid status. Must be 'approved' or 'rejected'.")

        return self.loan_dao.update_loan_status(loan_id, new_status)

    def get_loan_details(self, loan_id: int) -> Optional[Loan]:
        """Gets details for a single loan."""
        return self.loan_dao.get_loan_by_id(loan_id)
from typing import List, Optional
from dao.branch_dao import BranchDAO
from models.branch import Branch

class BranchController:
    """Handles business logic for branches."""

    def __init__(self):
        self.branch_dao = BranchDAO()

    def add_branch(self, bank_id: int, name: str, address: str, code: str,
                   contact: str, email: str) -> Optional[Branch]:
        """Adds a new branch."""
        branch = Branch(
            branch_id=None, bank_id=bank_id, branch_name=name, branch_address=address,
            branch_code=code, contact_number=contact, email=email, manager_id=None
        )
        return self.branch_dao.add_branch(branch)

    def find_all_branches(self) -> List[Branch]:
        """Finds all branches."""
        return self.branch_dao.get_all_branches()
class InsufficientFundsError(Exception):
    """Raised when a withdrawal amount exceeds available funds."""
    pass

class PrematureWithdrawalError(Exception):
    """Raised when a withdrawal from a Fixed Deposit is attempted before maturity."""
    pass

class InvalidLoanApproverError(Exception):
    """Raised when a user without the proper role tries to approve a loan."""
    pass

class DatabaseError(Exception):
    """Raised for general database-related errors."""
    pass
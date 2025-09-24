from controller.employee_controller import EmployeeController
from controller.customer_controller import CustomerController
from controller.account_controller import AccountController
from controller.branch_controller import BranchController
from controller.loan_controller import LoanController
from views import MainView, AdminView, EmployeeView
from exceptions import *


class BankApplication:
    def __init__(self):
        self.employee_controller = EmployeeController()
        self.customer_controller = CustomerController()
        self.account_controller = AccountController()
        self.branch_controller = BranchController()
        self.loan_controller = LoanController()
        self.current_user = None

    def run(self):
        """Main application loop."""
        while True:
            choice = MainView.display_main_menu()
            if choice == '1':
                self.login()
            elif choice == '2':
                MainView.display_message("Thank you for using the Bank Management System.")
                break
            else:
                MainView.display_error("Invalid choice. Please try again.")

    def login(self):
        """Handles the employee login process."""
        username, password = MainView.get_login_credentials()
        try:
            employee = self.employee_controller.login(username, password)
            if employee:
                self.current_user = employee
                MainView.display_message(f"Welcome, {self.current_user.get_username()}!")
                if self.current_user.get_role().lower() == 'manager':
                    self.handle_admin_menu()
                else:
                    self.handle_employee_menu()
            else:
                MainView.display_error("Login failed. Invalid username or password.")
        except DatabaseError as e:
            MainView.display_error(f"A database error occurred: {e}")

    def handle_admin_menu(self):
        """Handles the menu for managers/admins."""
        while True:
            choice = AdminView.display_admin_menu(self.current_user.get_username())
            if choice == '1':  # Manage Branches
                self.handle_branch_management()
            elif choice == '2':  # Manage Employees
                self.handle_employee_management()
            elif choice == '3':  # Manage Customers (Admins can also do this)
                self.handle_customer_management()
            elif choice == '4':  # Manage Loans
                self.handle_loan_management()
            elif choice == '5':  # Logout
                self.current_user = None
                MainView.display_message("You have been logged out.")
                break
            else:
                MainView.display_error("Invalid choice.")

    def handle_employee_menu(self):
        """Handles the menu for regular employees."""
        while True:
            choice = EmployeeView.display_employee_menu(self.current_user.get_username())
            if choice == '1':  # Manage Customers
                self.handle_customer_management()
            elif choice == '2':  # Manage Accounts
                self.handle_account_management()
            elif choice == '3':  # Logout
                self.current_user = None
                MainView.display_message("You have been logged out.")
                break
            else:
                MainView.display_error("Invalid choice.")

    # --- Management Sub-Handlers ---

    def handle_branch_management(self):
        while True:
            choice = AdminView.display_branch_menu()
            if choice == '1':  # Add Branch
                details = AdminView.get_new_branch_details()
                if details:
                    new_branch = self.branch_controller.add_branch(**details)
                    MainView.display_message(f"Branch '{new_branch.get_branch_name()}' added successfully.")
            elif choice == '2':  # View Branches
                branches = self.branch_controller.find_all_branches()
                AdminView.display_all_branches(branches)
            elif choice == '3':  # Back
                break
            else:
                MainView.display_error("Invalid choice.")

    def handle_employee_management(self):
        while True:
            choice = AdminView.display_employee_menu()
            if choice == '1':  # Register Employee
                branches = self.branch_controller.find_all_branches()
                details = AdminView.get_new_employee_details(branches)
                if details:
                    new_emp = self.employee_controller.register_employee(**details)
                    MainView.display_message(f"Employee '{new_emp.get_username()}' registered successfully.")
            elif choice == '2':  # Back
                break
            else:
                MainView.display_error("Invalid choice.")

    def handle_loan_management(self):
        while True:
            choice = AdminView.display_loan_menu()
            if choice == '1':  # View Pending Loans
                loans = self.loan_controller.get_pending_loans()
                AdminView.display_pending_loans(loans)
            elif choice == '2':  # Process Loan
                loan_id, status = AdminView.get_loan_processing_details()
                if loan_id and status:
                    try:
                        success = self.loan_controller.process_loan_request(loan_id, status, self.current_user)
                        if success:
                            MainView.display_message(f"Loan {loan_id} has been {status}.")
                        else:
                            MainView.display_error(f"Could not process loan {loan_id}.")
                    except (InvalidLoanApproverError, ValueError) as e:
                        MainView.display_error(str(e))
            elif choice == '3':  # Back
                break
            else:
                MainView.display_error("Invalid choice.")

    def handle_customer_management(self):
        while True:
            choice = EmployeeView.display_customer_menu()
            if choice == '1':  # Add Customer
                branches = self.branch_controller.find_all_branches()
                details = EmployeeView.get_new_customer_details(branches)
                if details:
                    new_cust = self.customer_controller.add_customer(**details)
                    MainView.display_message(
                        f"Customer '{new_cust.get_name()}' added with ID {new_cust.get_customer_id()}.")
            elif choice == '2':  # View Customer
                cust_id = EmployeeView.get_customer_id()
                if cust_id:
                    customer = self.customer_controller.find_customer_by_id(cust_id)
                    accounts = self.account_controller.account_dao.get_accounts_by_customer_id(
                        cust_id) if customer else []
                    EmployeeView.display_customer_details(customer, accounts)
            elif choice == '3':  # View All Customers
                customers = self.customer_controller.find_all_customers()
                EmployeeView.display_all_customers(customers)
            elif choice == '4':  # Update Customer
                cust_id = EmployeeView.get_customer_id()
                if cust_id:
                    customer = self.customer_controller.find_customer_by_id(cust_id)
                    if customer:
                        name, addr, phone, email = EmployeeView.get_updated_customer_details(customer)
                        success = self.customer_controller.update_customer_details(cust_id, name, addr, phone, email)
                        if success:
                            MainView.display_message("Customer updated.")
                        else:
                            MainView.display_error("Update failed.")
                    else:
                        MainView.display_error("Customer not found.")
            elif choice == '5':  # Back
                break
            else:
                MainView.display_error("Invalid choice.")

    def handle_account_management(self):
        while True:
            choice = EmployeeView.display_account_menu()
            if choice == '1':  # Create Account
                customers = self.customer_controller.find_all_customers()
                details = EmployeeView.get_new_account_details(customers)
                if details:
                    ac_type = details.pop("type")
                    if ac_type == 'savings':
                        new_acc = self.account_controller.create_savings_account(**details,
                                                                                 branch_id=self.current_user.get_branch_id())
                    else:
                        new_acc = self.account_controller.create_current_account(**details,
                                                                                 branch_id=self.current_user.get_branch_id())
                    MainView.display_message(f"Account created with ID {new_acc.get_account_id()}.")
            elif choice == '2':  # Deposit
                acc_id, amount = EmployeeView.get_transaction_details()
                if acc_id and amount:
                    try:
                        self.account_controller.deposit(acc_id, amount)
                        MainView.display_message("Deposit successful.")
                    except (ValueError, DatabaseError) as e:
                        MainView.display_error(str(e))
            elif choice == '3':  # Withdraw
                acc_id, amount = EmployeeView.get_transaction_details()
                if acc_id and amount:
                    try:
                        self.account_controller.withdraw(acc_id, amount)
                        MainView.display_message("Withdrawal successful.")
                    except (ValueError, InsufficientFundsError, DatabaseError) as e:
                        MainView.display_error(str(e))
            elif choice == '4':  # Transfer
                from_id, to_id, amount = EmployeeView.get_transfer_details()
                if from_id and to_id and amount:
                    try:
                        success = self.account_controller.transfer_funds(from_id, to_id, amount)
                        if success:
                            MainView.display_message("Transfer successful.")
                        else:
                            MainView.display_error("Transfer failed.")
                    except (ValueError, InsufficientFundsError, DatabaseError) as e:
                        MainView.display_error(str(e))
            elif choice == '5':  # View Account
                acc_id = EmployeeView.get_account_id()
                if acc_id:
                    account = self.account_controller.get_account_details(acc_id)
                    transactions = self.account_controller.get_account_transactions(acc_id) if account else []
                    EmployeeView.display_account_details(account, transactions)
            elif choice == '6':  # Back
                break
            else:
                MainView.display_error("Invalid choice.")


if __name__ == "__main__":
    app = BankApplication()
    app.run()
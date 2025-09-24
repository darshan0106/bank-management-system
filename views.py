import getpass
from datetime import datetime


class MainView:
    @staticmethod
    def display_main_menu():
        print("\n===== Bank Management System =====")
        print("1. Employee Login")
        print("2. Exit")
        return input("Choose an option: ")

    @staticmethod
    def display_message(message):
        print(f"\n[INFO] {message}")

    @staticmethod
    def display_error(message):
        print(f"\n[ERROR] {message}")

    @staticmethod
    def get_login_credentials():
        username = input("Enter username: ")
        password = getpass.getpass("Enter password: ")  # Hides password input
        return username, password


class AdminView:
    @staticmethod
    def display_admin_menu(admin_name):
        print(f"\n--- Admin Menu (Logged in as: {admin_name}) ---")
        print("1. Manage Branches")
        print("2. Manage Employees")
        print("3. Manage Customers")
        print("4. Manage Loans")
        print("5. Logout")
        return input("Choose an option: ")

    @staticmethod
    def display_branch_menu():
        print("\n-- Branch Management --")
        print("1. Add New Branch")
        print("2. View All Branches")
        print("3. Back to Admin Menu")
        return input("Choose an option: ")

    @staticmethod
    def get_new_branch_details():
        print("\nEnter new branch details:")
        # In a real app, bank_id might be dynamic. Here we assume 1.
        return {
            "bank_id": 1,
            "name": input("Branch Name: "),
            "address": input("Address: "),
            "code": input("Branch Code (e.g., B001): "),
            "contact": input("Contact Number: "),
            "email": input("Email: ")
        }

    @staticmethod
    def display_all_branches(branches):
        print("\n--- List of All Branches ---")
        if not branches:
            print("No branches found.")
            return
        for branch in branches:
            print(str(branch))

    @staticmethod
    def display_employee_menu():
        print("\n-- Employee Management --")
        print("1. Register New Employee")
        print("2. Back to Admin Menu")
        return input("Choose an option: ")

    @staticmethod
    def get_new_employee_details(branches):
        print("\nEnter new employee details:")
        AdminView.display_all_branches(branches)
        if not branches:
            return None
        try:
            branch_id = int(input("Assign to Branch ID: "))
            details = {
                "username": input("Username: "),
                "password": getpass.getpass("Password: "),
                "email": input("Email: "),
                "phone_number": input("Phone Number: "),
                "role": input("Role (e.g., Manager, Clerk): "),
                "salary": float(input("Salary: ")),
                "hire_date": datetime.strptime(input("Hire Date (YYYY-MM-DD): "), "%Y-%m-%d").date(),
                "branch_id": branch_id
            }
            return details
        except (ValueError, TypeError):
            MainView.display_error("Invalid input. Please check data formats.")
            return None

    @staticmethod
    def display_loan_menu():
        print("\n-- Loan Management --")
        print("1. View Pending Loan Applications")
        print("2. Process a Loan Application")
        print("3. Back to Admin Menu")
        return input("Choose an option: ")

    @staticmethod
    def display_pending_loans(loans):
        print("\n--- Pending Loan Applications ---")
        if not loans:
            print("No pending applications.")
            return
        for loan in loans:
            print(str(loan))

    @staticmethod
    def get_loan_processing_details():
        try:
            loan_id = int(input("Enter Loan ID to process: "))
            status = input("Enter new status ('approved' or 'rejected'): ").lower()
            if status not in ['approved', 'rejected']:
                MainView.display_error("Invalid status.")
                return None, None
            return loan_id, status
        except ValueError:
            MainView.display_error("Invalid Loan ID.")
            return None, None


class EmployeeView:
    @staticmethod
    def display_employee_menu(employee_name):
        print(f"\n--- Employee Menu (Logged in as: {employee_name}) ---")
        print("1. Manage Customers")
        print("2. Manage Accounts & Transactions")
        print("3. Logout")
        return input("Choose an option: ")

    @staticmethod
    def display_customer_menu():
        print("\n-- Customer Management --")
        print("1. Add New Customer")
        print("2. View Customer Details")
        print("3. View All Customers")
        print("4. Update Customer Details")
        print("5. Back to Main Menu")
        return input("Choose an option: ")

    @staticmethod
    def get_new_customer_details(branches):
        print("\nEnter new customer details:")
        AdminView.display_all_branches(branches)
        if not branches:
            return None
        try:
            return {
                "name": input("Name: "),
                "age": int(input("Age: ")),
                "gender": input("Gender: "),
                "address": input("Address: "),
                "phone_number": input("Phone Number: "),
                "email": input("Email: "),
                "aadhaar": input("Aadhaar Number: "),
                "branch_id": int(input("Home Branch ID: "))
            }
        except (ValueError, TypeError):
            MainView.display_error("Invalid input. Please check data formats.")
            return None

    @staticmethod
    def get_customer_id():
        try:
            return int(input("Enter Customer ID: "))
        except ValueError:
            MainView.display_error("Invalid ID.")
            return None

    @staticmethod
    def display_customer_details(customer, accounts):
        print("\n--- Customer Details ---")
        if not customer:
            MainView.display_error("Customer not found.")
            return
        print(str(customer))
        print("-- Accounts --")
        if not accounts:
            print("No accounts found for this customer.")
        for acc in accounts:
            print(f"  -> {str(acc)}")

    @staticmethod
    def display_all_customers(customers):
        print("\n--- All Customers ---")
        if not customers:
            print("No customers found.")
            return
        for cust in customers:
            print(str(cust))

    @staticmethod
    def get_updated_customer_details(customer):
        print("\nEnter new details (leave blank to keep current):")
        name = input(f"Name ({customer.get_name()}): ") or customer.get_name()
        address = input(f"Address ({customer.get_address()}): ") or customer.get_address()
        phone = input(f"Phone ({customer.get_phone_number()}): ") or customer.get_phone_number()
        email = input(f"Email ({customer.get_email()}): ") or customer.get_email()
        return name, address, phone, email

    @staticmethod
    def display_account_menu():
        print("\n-- Account & Transaction Management --")
        print("1. Create New Account")
        print("2. Deposit Funds")
        print("3. Withdraw Funds")
        print("4. Transfer Funds")
        print("5. View Account Details & Transactions")
        print("6. Back to Main Menu")
        return input("Choose an option: ")

    @staticmethod
    def get_new_account_details(customers):
        EmployeeView.display_all_customers(customers)
        if not customers: return None
        try:
            customer_id = int(input("Enter Customer ID to create account for: "))
            ac_type = input("Account Type (savings/current): ").lower()
            initial_balance = float(input("Initial Deposit Amount: "))

            details = {"customer_id": customer_id, "type": ac_type, "balance": initial_balance}
            if ac_type == 'savings':
                details['interest_rate'] = float(input("Interest Rate (%): "))
            elif ac_type == 'current':
                details['overdraft_limit'] = float(input("Overdraft Limit: "))
            else:
                MainView.display_error("Invalid account type.")
                return None
            return details
        except (ValueError, TypeError):
            MainView.display_error("Invalid input.")
            return None

    @staticmethod
    def get_transaction_details():
        try:
            account_id = int(input("Enter Account ID: "))
            amount = float(input("Enter Amount: "))
            return account_id, amount
        except ValueError:
            MainView.display_error("Invalid input.")
            return None, None

    @staticmethod
    def get_transfer_details():
        try:
            from_id = int(input("From Account ID: "))
            to_id = int(input("To Account ID: "))
            amount = float(input("Amount to transfer: "))
            return from_id, to_id, amount
        except ValueError:
            MainView.display_error("Invalid input.")
            return None, None, None

    @staticmethod
    def get_account_id():
        try:
            return int(input("Enter Account ID to view: "))
        except ValueError:
            MainView.display_error("Invalid ID.")
            return None

    @staticmethod
    def display_account_details(account, transactions):
        print("\n--- Account Details ---")
        if not account:
            MainView.display_error("Account not found.")
            return
        print(str(account))
        print("-- Transaction History --")
        if not transactions:
            print("No transactions found.")
        for tx in transactions:
            print(f"  -> {str(tx)}")
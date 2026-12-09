
class BankAccount:

    # Constructor
    def __init__(self, account_holder, account_number, balance=0, account_type="Savings"):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
        self.account_type = account_type

    # Deposit Method
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful!")
        else:
            print("Invalid deposit amount!")

    # Withdraw Method
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawal successful!")

    # Display Account Information
    def display_info(self):
        print("\n===== ACCOUNT SUMMARY =====")
        print(f"Account Holder: {self.account_holder}")
        print(f"Account Number: {self.account_number}")
        print(f"Account Type: {self.account_type}")
        print(f"Current Balance: ₱{self.balance}")

    # Check Balance
    def check_balance(self):
        return self.balance


# Create an object
account1 = BankAccount("Arjune", 1001, 5000, "Savings")

print("===== BANK ACCOUNT SYSTEM =====")

account1.display_info()

print("\nDepositing: ₱1500")
account1.deposit(1500)

print("\nWithdrawing: ₱2000")
account1.withdraw(2000)

account1.display_info()

print("\nBalance:", account1.check_balance())


# Second Account
account2 = BankAccount("Daniel", 1002, 3000)

account2.display_info()

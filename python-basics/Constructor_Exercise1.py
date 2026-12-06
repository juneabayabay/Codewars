# Exercise 1
class BankAccount:
  def __init__(self, account_holder, account_number, balance):
    self.account_holder = account_holder
    self.account_number = account_number
    self.balance = balance

  def display_account(self):
    print("--- ACCOUNT INFORMATION ---")
    print(f"Account Holder: {self.account_holder}")
    print(f"Account Number: {self.account_number}")
    print(f"Balance: {self.balance}")

  def deposit(self, amount):
    self.balance = self.balance + amount

    print("Deposit successful!")
    print(f"New Balance: {self.balance}")
    

account1 = BankAccount("Michael", "ACC001", 5000)

account1.deposit(2000)

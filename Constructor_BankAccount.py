class BankAccount:

    def __init__(self, owner, account_number, balance):
        self.owner = owner
        self.account_number = account_number
        self.balance = balance


# Create your first object
account1 = BankAccount("Alex", 1001, 5000)

# Create your second object
account2 = BankAccount("Sarah", 1002, 10000)


# Display account information
print(account1.owner)
print(account1.account_number)
print(account1.balance)

print(account2.owner)
print(account2.account_number)
print(account2.balance)

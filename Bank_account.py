
class BankAccount:

    # Class Attribute
    bank_name = "Python National Bank"

    # Constructor
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    # Instance Method
    def show_balance(self):
        print(f"Name: {self.account_holder}")
        print(f"Balance: {self.balance}")

    # Class Method
    @classmethod
    def show_bank_name(cls):
        return cls.bank_name

    # Static Method
    @staticmethod
    def is_valid_amount(amount):
        if amount > 0:
            return True
        else:
            return False


# Create an Object
account1 = BankAccount("Michael", 5000)

# Call Instance Method
account1.show_balance()

# Call Class Method
print("Bank Name:", BankAccount.show_bank_name())

# Call Static Method
print("Is 1000 valid?", BankAccount.is_valid_amount(1000))
print("Is -500 valid?", BankAccount.is_valid_amount(-500))

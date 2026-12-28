# 1. DECORATOR
def log_process(func):

    def wrapper(transaction):

        print("Starting transaction...")

        result = func(transaction)

        print("Transaction completed!")

        return result

    return wrapper


# 2. GENERATOR
def generate_transactions():

    transactions = [
        {"id": 1, "amount": 100},
        {"id": 2, "amount": 250},
        {"id": 3, "amount": 500}
    ]

    for transaction in transactions:
        yield transaction


# 3. DECORATED FUNCTION
@log_process
def process_transaction(transaction):

    print(
        f"Processing transaction {transaction['id']}"
    )

    return transaction["amount"]


# 4. ITERATE THROUGH GENERATOR
transactions = generate_transactions()

for transaction in transactions:

    amount = process_transaction(transaction)

    print("Amount:", amount)
    print("----------------")

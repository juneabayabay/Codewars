# This is a generator function
def even_numbers():

    # yield gives one value at a time
    yield 10

    # The generator remembers where it stopped
    yield 20

    yield 30

    yield 40

    yield 50


# Call the generator function
numbers = even_numbers()

# Get the values one by one using next()
print(next(numbers))  # 2
print(next(numbers))  # 4
print(next(numbers))  # 6
print(next(numbers))  # 8
print(next(numbers))  # 10

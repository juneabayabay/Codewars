def get_numbers():
  yield 1
  yield 2
  yield 3

numbers = get_numbers()

print(numbers)

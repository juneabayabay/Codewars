def number_generator():
    for num in range(1, 6):
        yield num

for number in number_generator():
    print(number)

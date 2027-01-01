def my_decorator(func):

    def wrapper():
        print("One")

        func()

        print("Three")

    return wrapper


@my_decorator
def hello():
    print("Two")


hello()

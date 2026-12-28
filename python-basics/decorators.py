def my_decorator(func):

    def wrapper():
        print("Starting function...")

        func()

        print("Function finished!")

    return wrapper


@my_decorator
def say_hello():
    print("Hello!")


say_hello()

def start_message(func):
    def run_program():
        print("Starting program...")

        func()

    return run_program


@start_message
def say_run():
    print("Program is running!")


say_run()

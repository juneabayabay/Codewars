class Student:
    def __init__(self, name):
        self.name = name
        print("Student object created")

    def __del__(self):
        print("Student object destroyed")

student1 = Student("Arjune")
del student1

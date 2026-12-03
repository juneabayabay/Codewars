class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def introduce(self):
        print("My name is", self.name)
        print("I am", self.age, "years old")
        print("My course is", self.course)


# Creating objects
student1 = Student("John", 20, "BSIT")
student2 = Student("Maria", 21, "BSCS")

# Calling methods
student1.introduce()
print()
student2.introduce()

# Class
class Student:

    # Constructor
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course # This constructor instantiate the paramter

    # Method 
    def display_info(self):
        print("Student Information")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


# Creating objects with the value 
student1 = Student("John", 20, "BSIT")
student2 = Student("Maria", 21, "BSCS")

# Calling methods
student1.display_info()

print("----------------")

student2.display_info()

class Student:

    # Class attribute
    school = "ABC University"

    def __init__(self, name, age):
        # Instance attributes
        self.name = name
        self.age = age


student1 = Student("John", 20)
student2 = Student("Sarah", 22)

print(student1.name)
print(student1.school)

print(student2.name)
print(student2.school)

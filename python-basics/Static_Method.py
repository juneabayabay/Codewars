class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @staticmethod
    def check_eligibility(age):
        if age >= 18:
            return "Eligible"
        else:
            return "Not Eligible"


student1 = Student("John", 20)

print(student1.name)
print(student1.age)

print(Student.check_eligibility(20))
print(Student.check_eligibility(15))

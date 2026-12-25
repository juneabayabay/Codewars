class Student:

    school = "ABC University"

    def __init__(self, name):
        self.name = name

    # Instance method
    def display(self):
        print(self.name)

    # Class method
    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school

    # Static method
    @staticmethod
    def is_passing(score):
        return score >= 75


student = Student("Mark")

student.display()

Student.change_school("XYZ University")
print(Student.school)

print(Student.is_passing(85))

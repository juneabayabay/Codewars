
from abc import ABC, abstractmethod


# ==========================================
# 1. STUDENT CLASS
# ==========================================

class Student:

    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
            print("Grade added successfully!")
        else:
            print("Invalid grade. Enter 0 to 100.")

    def calculate_average(self):
        if len(self.grades) == 0:
            return 0

        return sum(self.grades) / len(self.grades)

    def get_status(self):
        if len(self.grades) == 0:
            return "No grades yet"

        if self.calculate_average() >= 75:
            return "PASSED"

        return "FAILED"

    def display_info(self):
        print("\n-----------------------------")
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grades: {self.grades}")
        print(f"Average: {self.calculate_average():.2f}")
        print(f"Status: {self.get_status()}")
        print("-----------------------------")


# ==========================================
# 2. STUDENT MANAGEMENT CLASS
# ==========================================

class StudentManagement:

    def __init__(self):
        self.students = {}

    def add_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ")

        try:
            age = int(input("Enter Student Age: "))

            if age <= 0:
                print("Age must be greater than zero.")
                return

        except ValueError:
            print("Invalid age. Please enter a number.")
            return

        student = Student(student_id, name, age)

        self.students[student_id] = student

        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students available.")
            return

        for student in self.students.values():
            student.display_info()

    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        student = self.students.get(student_id)

        if student:
            student.display_info()
        else:
            print("Student not found!")

    def add_student_grade(self):
        student_id = input("Enter Student ID: ")

        student = self.students.get(student_id)

        if student:
            try:
                grade = float(input("Enter Grade: "))
                student.add_grade(grade)

            except ValueError:
                print("Invalid grade. Please enter a number.")

        else:
            print("Student not found!")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        if student_id in self.students:
            del self.students[student_id]
            print("Student deleted successfully!")
        else:
            print("Student not found!")


# ==========================================
# 3. MAIN PROGRAM
# ==========================================

def main():

    management = StudentManagement()

    while True:

        print("\n================================")
        print("      STUDENT MANAGEMENT")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Add Student Grade")
        print("5. Delete Student")
        print("6. Exit")
        print("================================")

        choice = input("Choose an option: ")

        if choice == "1":
            management.add_student()

        elif choice == "2":
            management.view_students()

        elif choice == "3":
            management.search_student()

        elif choice == "4":
            management.add_student_grade()

        elif choice == "5":
            management.delete_student()

        elif choice == "6":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


# ==========================================
# 4. RUN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()

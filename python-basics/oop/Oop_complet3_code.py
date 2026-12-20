
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


# Inheritance
class Student(Person):
    def __init__(self, student_id, name, age, grade):
        super().__init__(name, age)
        self.__student_id = student_id  # Encapsulation
        self.grade = grade

    def get_student_id(self):
        return self.__student_id

    def introduce(self):
        print("\n--- Student Information ---")
        print(f"Student ID: {self.__student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")


# Main Management System
class StudentManagementSystem:

    def __init__(self):
        self.students = []

    # Add student
    def add_student(self):
        student_id = input("Enter Student ID: ")

        if self.find_student(student_id):
            print("Student ID already exists!")
            return

        name = input("Enter Name: ")
        
        try:
            age = int(input("Enter Age: "))
            grade = float(input("Enter Grade: "))
        except ValueError:
            print("Invalid input! Please enter numbers.")
            return

        student = Student(student_id, name, age, grade)
        self.students.append(student)

        print("Student added successfully!")

    # Display all students
    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.introduce()

    # Search student
    def find_student(self, student_id):
        for student in self.students:
            if student.get_student_id() == student_id:
                return student
        return None

    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        student = self.find_student(student_id)

        if student:
            student.introduce()
        else:
            print("Student not found.")

    # Update student
    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        student = self.find_student(student_id)

        if student:
            student.name = input("Enter new name: ")

            try:
                student.age = int(input("Enter new age: "))
                student.grade = float(input("Enter new grade: "))
            except ValueError:
                print("Invalid input!")
                return

            print("Student updated successfully!")
        else:
            print("Student not found.")

    # Delete student
    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        student = self.find_student(student_id)

        if student:
            self.students.remove(student)
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    # Application menu
    def run(self):
        while True:
            print("\n==============================")
            print(" STUDENT MANAGEMENT SYSTEM")
            print("==============================")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice! Try again.")


# Run the application
if __name__ == "__main__":
    app = StudentManagementSystem()
    app.run()

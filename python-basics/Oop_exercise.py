students = {
    "John": 85,
    "Maria": 92,
    "Alex": 78,
    "Sarah": 95,
    "David": 67
}


# Calculate average grade
def calculate_average(students):
    total = sum(students.values())
    average = total / len(students)
    return average


# Get student with highest grade
def get_highest_student(students):
    highest = max(students, key=students.get)
    return highest, students[highest]


# Get students who passed
def get_passed_students(students):
    passed = []

    for name, grade in students.items():
        if grade >= 75:
            passed.append(name)

    return passed


# Get student with lowest grade (Bonus)
def get_lowest_student(students):
    lowest = min(students, key=students.get)
    return lowest, students[lowest]


# Display results
print("===== STUDENT GRADE MANAGEMENT =====")

print("\nStudents:")
for name, grade in students.items():
    print(f"{name}: {grade}")

average = calculate_average(students)
print(f"\nAverage Grade: {average:.1f}")

highest_name, highest_grade = get_highest_student(students)
print(f"\nHighest Student: {highest_name} ({highest_grade})")

print("\nPassed Students:")
for student in get_passed_students(students):
    print(student)

lowest_name, lowest_grade = get_lowest_student(students)
print(f"\nLowest Student: {lowest_name} ({lowest_grade})")

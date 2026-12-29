# Create a list of student names
students = ["John", "Mark", "Anna", "Peter"] 

# Convert the list into an iterator
student_iterator = iter(students)

# Get the first student
print(next(student_iterator))  # John

# Get the second student
print(next(student_iterator))  # Mark

# Get the third student
print(next(student_iterator))  # Anna

# Get the fourth student
print(next(student_iterator))  # Peter

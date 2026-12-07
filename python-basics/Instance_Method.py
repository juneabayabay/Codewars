class Student:
  def __init__(self, name, course, grade):
    self.name = name
    self.course = course
    self.grade = grade
  def introduce(self):
    print(f"Name: {self.name}")
    print(f"course: {self.course}")
  def show_grade(self):
    if self.grade >= 75:
      print("passed")
    else:
      print("failed")
      
student1 = Student("Arjune", "Bsit", 65)
student2 = Student("Marc","Bsit", 90)

student1.introduce()
student1.show_grade()

print("")

student2.introduce()
student2.show_grade()

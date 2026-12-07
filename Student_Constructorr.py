class Student:
  def __init__(self, name, course, year):
    self.name = name
    self.course = course
    self.year = year
    
  def information(self):
    print(f"Name: {self.name}")
    print(f"Course: {self.course}")
    print(f"Year: {self.year}")

s1 = Student("Mark","BSIT",2)
s2 = Student("Sarah","BSCS",3)

s1.information()
print()
s2.information()

# create an Employee Information System
class Employee:
  def __init__(self, name, age, position):
    self.name = name
    self.age = age
    self.position = position
  def display_details(self):
    print(f"Employee Name: {self.name} \n Age: {self.age} \n position: {self.position}")

em1 = Employee("Alex", 25 , "Programmer" )
em2 = Employee("Sarah", 28, "Manager")

em1.display_details()
print()
em2.display_details()

print(isinstance(em1,Employee))

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age
  def info(self):
    print(f"Name: {self.name}")
    print(f"Age: {self.age}")

p1 = Person("Alice", 25)

p1.info()


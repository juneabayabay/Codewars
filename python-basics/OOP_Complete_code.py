
from abc import ABC, abstractmethod


# =====================================
# 1. ABSTRACTION
# =====================================

class Person(ABC):

    # CLASS VARIABLE
    total_persons = 0

    # CONSTRUCTOR
    def __init__(self, name, age):
        self._name = name
        self._age = age

        Person.total_persons += 1

    # ENCAPSULATION: GETTER
    @property
    def name(self):
        return self._name

    # ENCAPSULATION: SETTER
    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value <= 0:
            raise ValueError("Age must be positive")
        self._age = value

    # ABSTRACT METHOD
    @abstractmethod
    def introduce(self):
        pass

    # METHOD OVERLOADING-LIKE BEHAVIOR
    # Python uses default arguments instead of
    # traditional method overloading.
    def display_info(self, show_age=False):
        print(f"Name: {self.name}")

        if show_age:
            print(f"Age: {self.age}")

    # CLASS METHOD
    @classmethod
    def get_total_persons(cls):
        return cls.total_persons

    # STATIC METHOD
    @staticmethod
    def is_adult(age):
        return age >= 18


# =====================================
# 2. COMPOSITION
# =====================================

class Address:

    def __init__(self, city, province):
        self.city = city
        self.province = province

    def get_address(self):
        return f"{self.city}, {self.province}"


# =====================================
# 3. INHERITANCE
# =====================================

class Student(Person):

    def __init__(self, name, age, course, grade, address):
        super().__init__(name, age)

        self.course = course
        self.grade = grade

        # COMPOSITION
        self.address = address

    # METHOD OVERRIDING
    def introduce(self):
        print(
            f"Hello! I am {self.name}, "
            f"a student taking {self.course}."
        )

    def show_role(self):
        print("I am a student.")

    def display_details(self):
        print("\n--- STUDENT DETAILS ---")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.grade}")
        print(f"Address: {self.address.get_address()}")


# =====================================
# 4. INHERITANCE
# =====================================

class Teacher(Person):

    def __init__(self, name, age, subject):
        super().__init__(name, age)

        self.subject = subject

    # METHOD OVERRIDING
    def introduce(self):
        print(
            f"Hello! I am {self.name}, "
            f"and I teach {self.subject}."
        )

    def show_role(self):
        print("I am a teacher.")


# =====================================
# 5. POLYMORPHISM
# =====================================

def introduce_person(person):
    person.introduce()


# =====================================
# 6. MAIN PROGRAM
# =====================================

def main():

    try:

        # CREATING OBJECTS
        address1 = Address("Cainta", "Rizal")

        student1 = Student(
            "John",
            20,
            "BSIT",
            95,
            address1
        )

        teacher1 = Teacher(
            "Mr. Smith",
            35,
            "Programming"
        )

        # DISPLAY STUDENT INFORMATION
        student1.display_details()

        # ENCAPSULATION
        student1.name = "John Doe"

        print("\n--- ENCAPSULATION ---")
        print("Updated Name:", student1.name)

        # METHOD OVERLOADING-LIKE BEHAVIOR
        print("\n--- METHOD OVERLOADING ---")

        student1.display_info()
        student1.display_info(True)

        # POLYMORPHISM
        print("\n--- POLYMORPHISM ---")

        introduce_person(student1)
        introduce_person(teacher1)

        # INHERITANCE
        print("\n--- INHERITANCE ---")

        student1.show_role()
        teacher1.show_role()

        # STATIC METHOD
        print("\n--- STATIC METHOD ---")

        print("Is John an adult?",
              Person.is_adult(student1.age))

        # CLASS METHOD
        print("\n--- CLASS METHOD ---")

        print("Total Persons:",
              Person.get_total_persons())

    except ValueError as error:
        print("Error:", error)


# PROGRAM EXECUTION
if __name__ == "__main__":
    main()

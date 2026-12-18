
import math

class Vector:
    def __init__(self, coordinates: list):
        self.coordinates = coordinates

    def add(self, other):
        if len(self.coordinates) != len(other.coordinates):
            raise ValueError("Vectors must have the same length")
        return Vector([a + b for a, b in zip(self.coordinates, other.coordinates)])

    def subtract(self, other):
        if len(self.coordinates) != len(other.coordinates):
            raise ValueError("Vectors must have the same length")
        return Vector([a - b for a, b in zip(self.coordinates, other.coordinates)])

    def dot(self, other):
        if len(self.coordinates) != len(other.coordinates):
            raise ValueError("Vectors must have the same length")
        return sum(a * b for a, b in zip(self.coordinates, other.coordinates))

    def norm(self):
        return math.sqrt(sum(x ** 2 for x in self.coordinates))

    def __str__(self):
        return "(" + ",".join(map(str, self.coordinates)) + ")"

    def equals(self, other):
        return self.coordinates == other.coordinates

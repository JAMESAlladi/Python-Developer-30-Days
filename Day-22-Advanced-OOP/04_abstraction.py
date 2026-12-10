# Day 22 - Python Abstraction

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        """Return the shape's area."""
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius**2


shapes = [Rectangle(5, 3), Circle(4)]

for shape in shapes:
    print(f"{type(shape).__name__} area:", shape.area())

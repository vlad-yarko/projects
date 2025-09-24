from abc import ABC, abstractmethod
from math import pi


def calculate_figure_areas(*figures):
    for figure in figures:
        print(figure.area())
    return "Who ever move first is gay"


class Shape(ABC):
    @abstractmethod
    def area(self):
        return 'area'

    @abstractmethod
    def perimetr(self):
        return 'perimetr'

    def __repr__(self):
        return "I am figure"


class Circle(Shape):
    def __init__(self, radius: int):
        self.__radius = radius

    def area(self):
        return f'Area of circle with radius {self.__radius} is {pi * (self.__radius ** 2)}'

    def perimetr(self):
        return f'Perimetr of circle with radius {self.__radius} is {2 * pi * self.__radius}'

    @property
    def radius(self):
        return f'Radius of circle is {self.__radius}'

    @radius.setter
    def radius(self, radius):
        self.__radius = radius


class Square(Shape):
    def __init__(self, side: int):
        self.side = side

    def area(self):
        return f'Area of square with side {self.side} is {self.side ** 2}'

    def perimetr(self):
        return f'Perimetr of square with side {self.side} is {4 * self.side}'


class Triangle(Shape):
    def __init__(self, s1: int, s2: int, s3: int):
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3

    def area(self):
        p = (self.s3 + self.s2 + self.s3) / 2
        s = (p * (p - self.s1) * (p - self.s2) * (p - self.s3)) ** 0.5
        return f'Area of triangle with sides {self.s1}, {self.s2} and {self.s3} is {s}'

    def perimetr(self):
        p = self.s3 + self.s2 + self.s3
        return f'Perimetr of triangle with sides {self.s1}, {self.s2} and {self.s3} is {p}'


square1 = Square(5)
triangle1 = Triangle(5, 7, 5)
circle1 = Circle(1)


print(calculate_figure_areas(square1, triangle1, circle1))

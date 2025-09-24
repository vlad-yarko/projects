from math import pi


class Circle:
    def __init__(self, radius):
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


circle1 = Circle(5)

print(circle1.radius)
print(circle1.perimetr())
print(circle1.area())

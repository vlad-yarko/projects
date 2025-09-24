class Rectangle:
    """Коментарів не буде ибо нефиг"""

    def __init__(self, height, width):
        self.height = height
        self.width = width

    def area(self):
        return self.width * self.height


rectangular = Rectangle(4, 5)
print(rectangular.area())
rectangular.height = 7
print(rectangular.area())
class MathOperations:
    """Коментарів не буде ибо нефиг"""

    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def multiply(cls, a, b):
        return a * b


print(MathOperations.add(2, 3))
print(MathOperations.multiply(1, 2))

math = MathOperations()

print(math.add(3, 4))
print(math.multiply(2, 3))
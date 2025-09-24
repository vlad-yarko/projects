class Human:
    def __init__(self, age):
        self.age = age

    def __abs__(self):
        return abs(self.age)


human1 = Human(-5)

print(abs(human1))
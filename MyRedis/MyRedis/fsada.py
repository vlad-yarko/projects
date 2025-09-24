class Person:
    def __init__(self, name):
        self.name = name


p1 = Person('a')
p2 = Person('b')

a = [p1]
a.remove(p2)
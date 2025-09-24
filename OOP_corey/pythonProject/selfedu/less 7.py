class Point:
    bubu = 'bubu'

    def __init__(self, p):
        self.p = p
        self.bubu = self.bubu

    def __delattr__(self, item):
        if item == 'p':
            print(f'You cannot delete attribute {item}')
        else:
            return object.__delattr__(self, item)

point1 = Point(1)
print(point1.p)

del point1.p
del point1.bubu

print(point1.__dict__)
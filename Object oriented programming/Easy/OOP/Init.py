import random
class Cat:
    def __init__(self):
        self.age = random.choice(range(1, 20))


class British(Cat):
    breed = "British"

tom = British()
print(tom.age)



class Person:
    def __init__(self):
        self.age = 17
        self.height = 175


person_1 = Person()
person_2 = Person()

person_1.hair_color = 'black'
person_2.hair_color = 'white'
person_1.height = 165


person_1.x = 'sdfhjsfd'
print(person_1.__dict__)

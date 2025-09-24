class Person:
    population = 0

    def __init__(self, name, pay):
        self.name = name
        self.pay = pay

        Person.population += 1

    def __repr__(self):
        return f'Person("{self.name}")'

    def __str__(self):
        return 'Basic class of people'

    def __add__(self, other):
        return self.pay + other.pay

    def __len__(self):
        return len(self.name)


person1 = Person("John", 8)

print(len(person1))
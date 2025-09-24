class Person:
    def __init__(self, name, last_name, pay):
        self.name = name
        self.last_name = last_name
        self.pay = pay

    @property
    def email(self):
        return f'{self.name}@{self.last_name}'

    @email.setter
    def email(self, email):
        name, surname = email.split()
        self.name = name
        self.last_name = surname

    @email.deleter
    def email(self):
        self.name = None
        self.last_name = None

    @property
    def full_name(self):
        return f'{self.last_name} {self.name}'


person1 = Person('John', 'Connor', 10)

person1.name = 'PUK'
person1.email = 'Koko Lolo'

print(person1.name)
print(person1.email)
print(person1.full_name)
del person1.email

print(person1.__dict__)

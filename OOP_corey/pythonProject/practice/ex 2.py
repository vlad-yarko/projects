from datetime import datetime


class Person:

    def __init__(self, name, country, date):
        self.name = name
        self.country = country
        self.date = date

    def age(self):
        age = datetime.today().year - datetime.strptime(self.date, '%Y-%m-%d').year
        return age


person1 = Person('John', 'America', '2009-08-03')

print(person1.__dict__)

print(person1.age())
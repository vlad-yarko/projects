class Person:
    def __init__(self, name, surname, age, work):
        self.name = name
        self.surname = surname
        self.age = age
        self.work = work

    def fullname(self):
        return f"{self.name} {self.surname} is {self.age} years old"


class Sexyman(Person):
    def __init__(self, name, surname, age, work, thongs_color):
        super().__init__(name, surname, age, work)
        self.thongs_color = thongs_color


class Doctor(Sexyman):
    def __init__(self, name, surname, age, work, thongs_color, robe_color):
        Sexyman.__init__(self, name, surname, age, work, thongs_color)
        self.robe_color = robe_color


doctor1 = Doctor('John', 'Connor', 21, 'Doctor', 'red', 'white')

print(issubclass(Person, Person))
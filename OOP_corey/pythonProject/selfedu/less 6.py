class Person:
    sex = 'sisi'

    def __init__(self, name):
        self.__name = name

    def __show_name(self):
        return self.__name


class Child(Person):
    def __init__(self, name, toy):
        super().__init__(name)
        self.toy = toy

    def plaki(self):
        return self.__name


person1 = Person('John')
child1 = Child('John', 'train')

del person1.sex
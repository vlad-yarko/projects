"""НЕТ КОМЕНТАРИЯМ"""


class Employee:
    def __init__(self, name, salary, department):
        self.name = name
        self._salary = salary
        self.__department = department

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, salary):
        self._salary = salary

    @property
    def department(self):
        return self.__department

    @department.setter
    def department(self, department):
        self.__department = department

    def calculate_salary(self):
        return f'Yeah {self.name}, here is your salary - {self._salary}!'

    def __repr__(self):
        return f"I AM {self.name}"


employee1 = Employee('John', 11000, 'Police')
employee2 = Employee('John', 2, 'IT')
employee3 = Employee('John', 2 ** 10, 'Бомж')


employee1.salary = 1488
print(employee1.salary)
print(employee1)

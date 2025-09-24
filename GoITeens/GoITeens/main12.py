from pprint import pp
employees = {
    'John': {
        'position': 'manager',
        'salary': 479830320570
    },
    'Lucy': {
        'position': 'Loh',
        'salary': 0
    },
    "Jane": {
        "position": "developer",
        "salary": 40000}
}


def new_employee():
    add_e = input("Do you want to add employee?> ")
    while add_e.upper() == 'YES':
        name, position, salary = input('What name?> '), input('What position will it have?> '), input('What sallary will it have?> ')
        employees[name] = {'position': position, 'salary': salary}
        pp(employees, indent=4)
        add_e = input("Do you want to add employee?> ")


def del_employee():
    em_for_del = input('Do you want to del employee?> ')
    while em_for_del.upper() == 'YES':
        name = input('Enter name of employee to del')
        employees.pop(name)
        pp(employees, indent=4)
        em_for_del = input('Do you want to del employee?> ')


def change_employee():
    change_em = input('Do you want to change employee?> ')
    while change_em.upper() == 'YES':
        name = input('Enter name of employee')
        change = input('Введи назви ключів, яких хочеш змінити через пробіл> ').split()
        for i in change:
            employees[name][i] = input(f'{i}> ')
            pp(employees, indent=4)
        change_em = input('Do you want to change employee?> ')


new_employee()
del_employee()
change_employee()

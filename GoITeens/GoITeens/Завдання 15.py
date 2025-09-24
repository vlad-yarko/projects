from pprint import pp
calendar = {}


def add_action():
    date = input('What date?> ')
    actions = input('What actions do you want to add?> ').split()
    calendar.setdefault(date, [])
    calendar[date].extend(actions)


def del_action():
    date = input('What date?> ')
    if date not in calendar:
        date = input('What date?> ')
    actions = input('What actions do you want to del?> ').split()
    for action in actions:
        calendar[date].remove(action)


def see_calendar():
    pp(calendar, indent=4)


def error():
    print('Відсутня команда')


all_functions = {'add': add_action, 'del': del_action, 'show': see_calendar}
user_input = input('What do you want to do?(add/del/show)> ')
while user_input != 'quit':
    all_functions.get(user_input, error)()
    user_input = input('What do you want to do?> ')
else:
    print('Bye')

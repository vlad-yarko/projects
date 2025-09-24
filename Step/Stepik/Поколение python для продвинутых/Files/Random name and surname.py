from random import choice
with open('first_names.txt', encoding='utf-8') as names1, open('last_names.txt', encoding='utf-8') as surnames1:
    names, surnames = names1.readlines(), surnames1.readlines()
    full_names = {}
    for i in range(3):
        name = choice(names).rstrip()
        surname = choice(surnames).rstrip()
        while name in full_names:
            name = choice(surnames).rstrip()
        full_names[name] = surname
    for name, surname in full_names.items():
        print(name, surname)

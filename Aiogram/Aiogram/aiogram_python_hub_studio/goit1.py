from math import factorial

#Завдання 1

print((lambda num: factorial(num))(5))

#Завдання 2

print(sum(map(lambda num: num ** 2, [1, 2, 3, 4])))

#Завдання 3


def substrings(substr, *args):
    return [word for word in args if substr in word]


#Всі три завдання в одну строку

print((lambda num: factorial(num))(5), sum(map(lambda num: num ** 2, [1, 2, 3, 4])), list(filter(lambda word: 'ma' in word, ['gfdf', 'fgds', 'machine'])), sep='\n')
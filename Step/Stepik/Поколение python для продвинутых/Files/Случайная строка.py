from random import choice
file = open('lines.txt', 'r', encoding='utf-8')
all_strings = file.readlines()
print(choice(all_strings))
file.close()
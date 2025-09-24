from random import randint
with open('random.txt', 'w', encoding='utf-8') as file:
    file.writelines([str(randint(111, 777)) + '\n' for i in range(25)])
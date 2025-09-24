with open('random1.txt', 'w', encoding='utf-8') as file:
    n = int(input('How many strings do you want to have in your file? '))
    file.writelines([input() + '\n' for j in range(n)])
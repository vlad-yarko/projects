file = open('C:/Projects/Step/Stepik/Поколение python для продвинутых/Matrix/numbers.txt', 'r', encoding='utf-8')
numbers = file.readlines()
print(int(numbers[0]) + int(numbers[1]))
file.close()
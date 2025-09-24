with open('nums.txt', 'r', encoding='utf-8') as file:
    total = 0
    for line in file.readlines():
        number = ''
        for char in line:
            if char.isdigit():
                number += char
            elif len(number) > 0:
                total += int(number)
                number = ''
    print(total)

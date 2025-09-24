n = int(input())

def guess(number):
    number = str(number).zfill(4)
    thouthands = number[0]
    huntreds = number[1]
    tens = number[2]
    units = number[3]
    numbers = (f"Цифра в позиции тысяч равна {thouthands}", f"Цифра в позиции сотен равна {huntreds}", f"Цифра в позиции десятков равна {tens}",f"Цифра в позиции единиц равна {units}")
    return '\n'.join(numbers)

print(guess(n))

a = input()
b = ['тысяч', 'сотен', 'десятков', 'единиц']
for i in range(4):
    print('Цифра в позиции ' + b[i] + ' равна ' + a[i])
a, b, c = int(input())

def random(number):
    a = number // 100 % 10
    b = number // 10 % 10
    c = number // 1 % 10
    print(a, b, c, sep='')
    print(a, c, b, sep='')
    print(b, a, c, sep='')
    print(b, c, a, sep='')
    print(c, a, b, sep='')
    print(c, b, a, sep='')

random(i)

a, b, c = input()

print(a+b+c)

from itertools import permutations
for i in permutations(input(), 3):
    print(''.join(i))
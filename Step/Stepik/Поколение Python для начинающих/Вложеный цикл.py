for i in range(8):
    for j in range(6):
        print('*', end='')
    print()

from time import *
for hours in range(24):
    for minutes in range(60):
        for seconds in range(60):
            print(hours, ':', minutes, ':', seconds, end='')
            sleep(1)
            print(end='\r')

n = int(input())
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(i, end="")
    print()

for i in range(1, 11):
    for j in range(1, 21):
        for k in range(1, 101):
            if 0.5 * k + 5 * j + 10 * i == 100 and i + j + k == 100:
                print(f"Bulls {i}", f"Cows {j}", f"Calves {k}", sep="\n")

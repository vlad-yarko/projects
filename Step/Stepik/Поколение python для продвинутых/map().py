numbers = [3.56773, 5.57668, 4.00914, 56.24241, 9.01344, 32.12013, 23.22222, 90.09873, 45.45, 314.1528, 2.71828, 1.41546]


def my_float(fl):
    return float(f'{fl:.2f}')


numbers = list(map(my_float, numbers))

for number in numbers:
    print(number)

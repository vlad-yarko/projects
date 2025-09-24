from math import sin


def square(num):
    return num ** 2


def cub(num):
    return num ** 3


def root(num):
    return num ** 0.5


def module(num):
    return abs(num)


def sina(num):
    return sin(num)


all_functions = {'квадрат': square, 'модуль': module, 'синус': sina, 'корень': root, 'куб': cub}

number = int(input())
func = input()
print(all_functions[func](number))

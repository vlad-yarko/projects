def add(*args):
    return sum(args)


def subtraction(*args):
    num = args[0]
    for i in args[1:]:
        num -= i
    return num


def multiplication(*args):
    num = 1
    for i in args:
        num *= i
    return num


def divide(*args):
    num = args[0]
    for i in args[1:]:
        num /= i
    return num


def square(*args):
    all_nums = list(map(lambda num: num ** 2, args))
    return all_nums


def root_square(*args):
    return list(map(lambda num: num ** 0.5, args))


def rotate(*args):
    return list(map(lambda num: int(str(num)[::-1]), args))


def nothing(*args):
    return 'Incorrect action'


def advanced_calculator(func, *args):
    all_funcs = {'+': add,
                 '-': subtraction,
                 '*': multiplication,
                 '/': divide,
                 'square': square,
                 'root': root_square,
                 'rotate num': rotate}

    return all_funcs.get(func, nothing)(*args)


print(advanced_calculator('+', 1, 2, 4))
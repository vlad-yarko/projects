from time import time


def time_of_func(func):
    def wrapper():
        start = time()
        func()
        return time() - start
    return wrapper


@time_of_func
def lst1():
    lst = list(range(1, 1000000))
    return lst


print(lst1())
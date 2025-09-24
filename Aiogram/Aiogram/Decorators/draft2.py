def decorator(func):
    def wrapper():
        print('Start')
        a = func()
        print('End')
        return a
    return wrapper


@decorator
def my_func():
    return 5


print(my_func())
def square_decorator(func):
    def wrapper(*args):
        a = func(*args)
        return a ** 2
    return wrapper


@square_decorator
def multiplication(n1, n2):
    return n1 * n2


print(multiplication(2, 5))

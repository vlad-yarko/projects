from functools import wraps


def my_decorator(func):
    @wraps(func)
    def wrapper():
        """I am function wrapper"""
        return func
    return wrapper


@my_decorator
def do_nothing():
    """I do nothing"""
    pass


print(do_nothing.__doc__)
def greeting(greet='Hello'):
    def decorator(func):
        def wrapper():
            text = func()
            return f'{greet} {text}'
        return wrapper
    return decorator


@greeting()
def my_friend():
    return 'John'


my_friend = greeting()(my_friend)
print(my_friend())
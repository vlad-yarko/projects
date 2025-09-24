def limit_calls(time):
    all_functions = []
    def decorator(func):
        def wrapper():
            all_functions.append(func)
            if all_functions.count(func) <= 3:
                return func()
            else:
                return 'Limit reached'
        return wrapper
    return decorator


@limit_calls(3)
def greet():
    return "Hello world"


print(greet())
print(greet())
print(greet())
print(greet())
print(greet())  
print(greet())
class Decorator:
    def __init__(self, func):
        self.func = func

    def __call__(self):
        print('Function have started')
        self.func()
        print('Function have ended')


@Decorator
def my_func():
    print('Hello world')


print(my_func)

'You just have started the bot'
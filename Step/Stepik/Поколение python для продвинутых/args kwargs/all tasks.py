def count_args(*args):
    return len(args)


def sq_sum(*args):
    return sum([i ** 2 for i in args])


def mean(*args):
    numbers = []
    for i in args:
        if type(i) in (int, float):
            numbers.append(i)
    if len(numbers) != 0:
        a = sum(numbers) / len(numbers)
    else:
        a = 0.0
    return a


def greet(name, *args):
    names = ['']
    for n in args:
        names.append('and')
        names.append(n)
    return 'Hello, ' + name + ' '.join(names) + '!'


def print_products1(*args):
    products = [product for product in args if isinstance(product, str) and len(product) > 0]
    if len(products) > 0:
        for ind, product in enumerate(products):
            print(f'{ind + 1}) {product}')
    else:
        print('Нет продуктов')


def print_products(*args):
    ind = 1
    for product in args:
        if isinstance(product, str) and len(product) > 0:
            print(f'{ind}) {product}')
            ind += 1
    if ind == 1:
        print('Нет продуктов')


def info_kwargs(**kwargs):
    for key in sorted(kwargs):
        print(key + ':', kwargs[key])

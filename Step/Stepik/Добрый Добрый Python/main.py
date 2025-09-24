t = {'ё': 'yo', 'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ж': 'zh',
     'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p',
     'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ф': 'f', 'х': 'h', 'ц': 'c', 'ч': 'ch', 'ш': 'sh',
     'щ': 'shch', 'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu', 'я': 'ya'}


def my_decorator(func):
    def wrapper(*args):
        return '-'.join(func(*args).split())
    return wrapper


@my_decorator
def get_list(s):
    new_s = ''
    for i in s.lower():
        if i in t or i.isalpha() or i in '!':
            new_s += t.get(i, i)
        else:
            new_s += ' '
    return new_s


print(get_list(input()))
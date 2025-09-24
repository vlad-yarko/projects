def merge(values):
    re = {}
    for dct in values:
        for key, value in dct.items():
            re.setdefault(key, set())
            re[key].add(value)
    return re


result = merge([{'a': 1, 'b': 2}, {'b': 10, 'c': 100}, {'a': 1, 'b': 17, 'c': 50}, {'a': 5, 'd': 777}])
print(result)
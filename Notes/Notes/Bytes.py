import sys

def remove_exclamation_marks(object):
    return tuple(i.replace('!', '') for i in object)

k = ("Hello World!!!", "Hello World")

print(remove_exclamation_marks(k))

def size(str):
    return sys.getsizeof(str)
print(size(k))
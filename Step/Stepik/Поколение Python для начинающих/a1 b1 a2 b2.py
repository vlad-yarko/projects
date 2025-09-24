a1 = int(input())
b1 = int(input())
a2 = int(input())
b2 = int(input())


def math():
    if a1 == b1 or a1 == b2 or b1 == a2:
        if a1 == b1 or a1 == b2:
            return a1
        elif b1 == a2:
            return b1
    elif a1 in range(a2, b2 +1) and b1 in range(a2, b2 +1):
        return a1, b1
    elif a2 in range(a1, b1 + 1) and b2 in range(a1, b1 + 1):
        return a2, b2
    elif a1 in range(a2, b2 + 1) and b1 in range(a2, b2 + 1):
        return a2, b2
    elif a2 in range(a1, b1 + 1) and b1 in range(a2, b2 + 1):
        return a2, b1
    elif a1 in range(a2, b2 + 1) and b2 in range(a1, b2 + 1):
        return a1, b2
    else:
        return "пустое множество"

result = math()

if isinstance(result, tuple):
    print(' '.join(map(str, result)))
else:
    print(result)


a = int(input())
b = int(input())
c = int(input())
d = int(input())

if a > c:
    a, b, c, d = c, d, a, b
if b < c:
    print('пустое множество')
elif b == c:
    print(b)
else:
    if b > d:
        b, d = d, b
    print(c, b)
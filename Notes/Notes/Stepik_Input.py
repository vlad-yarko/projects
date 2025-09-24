def p():
    count = 0
    l = []
    while True:
        k = input()
        count += 1
        l.append(k)
        if count == 3:
            break
    return '\n'.join(reversed(l))
print(p())


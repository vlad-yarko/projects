n = int(input())

def tanos(multiverse):
    if n % 2 == 0:
        k = n // 2
    else:
        k = (n // 2) + 1
    return k

print(tanos(n))
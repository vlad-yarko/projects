n = int(input())
for i in range(n):
    cls = input()
    if (len(cls) == 2
        and 'А' <= cls[1] <= 'П'
        and cls[1] != 'Ё'
        and '0' <= cls[0] <= '9'):
        print("YES")
    else:
        print("NO")

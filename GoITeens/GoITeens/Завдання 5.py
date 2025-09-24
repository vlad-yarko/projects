for i in range(int(input())):
    lst = []
    x = input().split()
    for j in x:
        lst.append(len(j))
    print(*lst)
    print()

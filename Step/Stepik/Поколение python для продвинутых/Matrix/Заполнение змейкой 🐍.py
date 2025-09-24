n, m = list(map(int, input().split()))
matrix = [[] for i in range(n)]
num = 1

for i in range(n):
    for j in range(num, num + m):
        matrix[i].append(j)
    num += m
    if i % 2 != 0:
        matrix[i].reverse()

for i in range(n):
    for j in range(m):
        print(str(matrix[i][j]).ljust(3), end=' ')
    print()
n, m = list(map(int, input().split()))
matrix = [[0] * m for i in range(n)]
counter = 1
for i in range():
    ind = 0
    for j in range(i - 1, 1, -1):
        matrix[ind][j] = counter
        counter += 1
        ind += 1
for i in range(n):
    for j in range(m):
        print(str(matrix[i][j]).ljust(3), end=' ')
    print()
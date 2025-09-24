n = int(input())
matrix = [[] for _ in range(n)]
for i in range(n):
    for j in range(n):
        matrix[i].append([0, 2][j > (n - i - 1)])
    matrix[i][n - i - 1] = 1
for i in range(n):
    print(*matrix[i])
n, m = list(map(int, input().split()))
matrix = [[j for j in range(i, n * m + 1, n)] for i in range(1, n + 1)]
for i in range(n):
    for j in range(m):
        print(str(matrix[i][j]).ljust(3), end=' ')
    print()
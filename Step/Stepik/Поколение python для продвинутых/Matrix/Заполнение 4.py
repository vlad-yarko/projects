n = int(input())
matrix = [[int(i >= j >= n - i - 1 or i <= j <= n - i - 1) for j in range(n)] for i in range(n)]
for i in range(n):
    for j in range(n):
        print(str(matrix[i][j]).ljust(3), end=' ')
    print()
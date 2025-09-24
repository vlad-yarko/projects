n = int(input())
m = int(input())
matrix = [[0] * m for i in range(n)]
for i in range(n):
    for j in range(m):
        matrix[i][j] = str(i * j).ljust(3)

for i in range(n):
    for j in range(m):
        print(matrix[i][j], end=' ')
    print()
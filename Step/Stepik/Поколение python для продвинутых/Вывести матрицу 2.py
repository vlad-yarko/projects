n, m = int(input()), int(input())
matrix = [[input() for j in range(m)] for n in range(n)]

# Usual matrix
for i in range(n):
    for j in range(m):
        print(matrix[i][j], end=' ')
    print()
print()

# Reversed matrix
for i in range(m):
    for j in range(n):
        print(matrix[j][i], end=' ')
    print()
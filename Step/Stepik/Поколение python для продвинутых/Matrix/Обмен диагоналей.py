n = int(input())
matrix = [input().split() for _ in range(n)]
i1 = -1
for i in range(n):
    matrix[i][i], matrix[i1][i] = matrix[i1][i], matrix[i][i]
    i1 -= 1
for i in range(n):
    print(*matrix[i])

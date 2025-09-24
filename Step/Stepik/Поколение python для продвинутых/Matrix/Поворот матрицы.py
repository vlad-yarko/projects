n = int(input())
matrix = [input().split() for _ in range(n)]
matrix_90 = []
for i in range(n):
    matrix_90.append([])
    for j in range(-1, -n - 1, -1):
        matrix_90[i].append(matrix[j][i])
for i in range(n):
    print(*matrix_90[i])

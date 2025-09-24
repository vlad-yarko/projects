n, m = list(map(int, input().split()))
matrix = [[] for i in range(n)]
ind = 1
for i in range(n):
    if ind == m + 1:
        ind = 1
    for j in range(ind, m + 1):
        matrix[i].append(j)
    if len(matrix[i]) < m:
        for k in range(1, m - len(matrix[i]) + 1):
            matrix[i].append(k)
    ind += 1

for i in range(n):
    for j in range(m):
        print(str(matrix[i][j]), end=' ')
    print()
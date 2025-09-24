n, m = list(map(int, input().split()))
matrix = [[] for _ in range(n)]
counter = 1
for i in range(n):
    for j in range(counter, counter + m):
        matrix[i].append(str(j))
    counter += m

for i in range(n):
    for j in range(m):
        print(matrix[i][j].ljust(3), end=' ')
    print()

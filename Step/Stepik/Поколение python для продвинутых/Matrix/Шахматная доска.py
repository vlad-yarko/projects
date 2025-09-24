n, m = list(map(int, input().split()))
matrix = []
for i in range(1, n + 1):
    desk = []
    if i % 2 != 0:
        desk.append('.')
    else:
        desk.append('*')
    for j in range(1, m):
        if desk[-1] == '.':
            desk.append('*')
        else:
            desk.append('.')
    matrix.append(desk)
for i in range(n):
    print(*matrix[i])
n = int(input())
m = int(input())
matrix = [input().split() for _ in range(n)]
first_col, second_col = list(map(int, input().split()))
for i in range(n):
    matrix[i][first_col], matrix[i][second_col] = matrix[i][second_col], matrix[i][first_col]
for i in range(n):
    print(*matrix[i])
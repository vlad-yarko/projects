n = int(input())
matrix = [input().split() for i in range(n)]
flag = 'YES'
for i in range(n):
    col = [matrix[j][i] for j in range(n)]
    if matrix[i] != col:
        flag = 'NO'
        break
print(flag)

# ИЛИ

n = int(input())
matrix = [input().split() for i in range(n)]
flag = 'YES'
for i in range(n):
    col = []
    for j in range(n):
        col.append(matrix[j][i])
    if matrix[i] != col:
        flag = 'NO'
        break
print(flag)
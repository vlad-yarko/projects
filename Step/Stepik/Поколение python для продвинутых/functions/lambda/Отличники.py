n = int(input())
print('YES' if all([any([input().split()[1] == '5' for j in range(int(input()))]) for i in range(n)]) else 'NO')
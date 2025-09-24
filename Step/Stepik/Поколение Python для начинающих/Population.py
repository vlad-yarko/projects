m = int(input())
p = int(input())
n = int(input())
p /= 100
for i in range(n):
    print(i + 1, m)
    m = m + m * p
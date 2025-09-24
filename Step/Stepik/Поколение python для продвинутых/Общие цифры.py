n = int(input())
x1 = set(i for i in input())
for i in range(n - 1):
    x = set(i for i in input())
    x1.intersection_update(x)
print(*sorted(map(int, x1)))
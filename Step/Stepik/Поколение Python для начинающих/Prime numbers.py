n = int(input())
flag = "YES"
if n <= 1:
    flag = "NO"
for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        flag = "NO"
        break

print(flag)

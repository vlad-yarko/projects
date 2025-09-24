a = input()
if len(a) % 2 == 0:
    print(a[len(a) // 2:] + a[:len(a) // 2])
else:
    print(a[len(a) // 2 + 1:] + a[:len(a) // 2 + 1])

s = input()
x = len(s)
a = x // 2 + x % 2
print(s[a:] + s[:a])

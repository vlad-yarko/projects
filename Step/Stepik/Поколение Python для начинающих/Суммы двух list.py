n = int(input())
lst = []
last_n = 0
for i in range(n):
    x = int(input())
    current_n = x
    next_number = last_n + current_n
    last_n = x
    lst.append(next_number)
del lst[0]
print(lst)

n, a = int(input()), int(input())
lst = []
for _ in range(n-1):
    b = int(input())
    lst.append(a + b)
    a = b
print(lst)
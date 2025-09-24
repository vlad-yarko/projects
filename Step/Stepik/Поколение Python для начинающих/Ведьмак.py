counter = 0
n = int(input())
k = n
state = True
while state:
    if k == 0:
        state = False
    elif k >= 25:
        k -= 25
        counter += 1
    elif k >= 10:
        k -= 10
        counter += 1
    elif k >= 5:
        k -= 5
        counter += 1
    elif k >= 1:
        k -= 1
        counter += 1
print(counter)

n = int(input())
k = 0
for i in (25, 10, 5, 1):
    while n // i > 0:
        k += 1
        n -= i
print(k)
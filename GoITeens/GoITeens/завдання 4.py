# print(sum(i for i in range(1, 101, 2)))

# Я зробив двома варіантами
print((x := input()).count(x[0]))

n = input()
counter = 0
j = n[0]
for i in n:
    if j == i:
        counter += 1
print(counter)

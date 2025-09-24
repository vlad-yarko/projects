n = int(input())
counter = 0
counter_1 = 0
for i in range(1, n + 1):
    for j in range(1, i + 1):
        counter += j
        print(counter, end="")
        counter -= counter
    for k in range(i, 1, -1):
        counter_1 += k - 1
        print(counter_1, end="")
        counter_1 -= counter_1
    print()
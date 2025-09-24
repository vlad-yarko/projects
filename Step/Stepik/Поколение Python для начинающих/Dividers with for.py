n1 = int(input())
n2 = int(input())
max_sum = 0
total = 0
divider = 0
for i in range(n1, n2 + 1):
    for j in range(1, n2 + 1):
        if i % j == 0:
            total += j
            if total > max_sum or (total == max_sum and i > divider):
                divider = i
                max_sum = total
    total -= total
print(divider, max_sum)

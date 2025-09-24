numbers = [34, 10, 4, 6, 10, 23, 90, 100, 21, 35, 95, 1, 36, 38, 19, 1, 6, 87, 1000, 13456, 360]
result = {}
yep = {i: [j for j in range(1, i + 1) if i % j == 0] for i in numbers}
for num in numbers:
    for j in range(1, num + 1):
        if num % j == 0 and j not in result.values():
            result.setdefault(num, []).append(j)
print(yep == result)
print(yep)
print(result)





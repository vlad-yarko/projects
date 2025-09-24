a = int(input())
b = int(input())
good_numbers = []
for num in range(a, b + 1):
    flag = True
    if '0' in str(num):
        continue
    else:
        for n in str(num):
            if num % int(n) != 0:
                flag = False
        if flag:
            good_numbers.append(num)
print(*good_numbers)
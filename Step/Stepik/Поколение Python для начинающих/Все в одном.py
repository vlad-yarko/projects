n = int(input())
last_digit = n % 10
count1 = 0
count2 = 0
count3 = 0
count4 = 0
count5 = 1
count6 = 0
while n > 0:
    n1 = n % 10
    if n1 == 3:
        count1 += 1
    if n1 == last_digit:
        count2 += 1
    if n1 % 2 == 0:
        count3 += 1
    if n1 > 5:
        count4 += n1
    if n1 > 7:
        count5 *= n1
    if n1 == 0 or n1 == 5:
        count6 += 1
    n //= 10
print(count1, count2, count3, count4, count5, count6, sep="\n")

n = int(input())
flag = "YES"
prev_digit = n % 10
n = n // 10

while n > 0:
    current_digit = n % 10
    if current_digit >= prev_digit:
        prev_digit = current_digit
        n = n // 10
    else:
        flag = "NO"
        break

print(flag)
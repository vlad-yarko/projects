num = 12345
product = 1
while num != 0:
    last_digit = num % 10
    product = product * last_digit
    num = num // 10
print(product)

n = int(input())
s = ""
while n != 0:
    last_n = n % 10
    s += str(last_n) + "\n"
    n = n // 10
print(s)
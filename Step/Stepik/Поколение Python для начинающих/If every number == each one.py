


arr = []
x = input()
for i in x:
    arr.append(int(i))
if min(arr) == max(arr):
    print("YES")
else:
    print("NO")


n = int(input())
m = n % 10
answer = 'YES'
while n != 0:
    if m != n % 10:
        answer = 'NO'
    n = n // 10
print(answer)

n = int(input())
min_digit = 9
max_digit = 0

while n > 0:
    last_digit = n % 10

    min_digit = min(min_digit, last_digit)
    max_digit = max(max_digit, last_digit)

    n //= 10

if min_digit == max_digit:
    print("YES")
else:
    print("NO")
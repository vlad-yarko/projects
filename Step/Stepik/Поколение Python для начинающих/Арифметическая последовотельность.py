a = int(input())
b = int(input())
c = int(input())

difference = (a + b) - a
difference1 = a - b
if difference == (b + c) - b:
    print("YES")
elif difference1 == b - c:
    print("YES")
else:
    print("NO")

a_1 = int(input())
a_2 = int(input())
a_3 = int(input())

if a_3 - a_2 == a_2 - a_1:
    print("YES")
else:
    print("NO")

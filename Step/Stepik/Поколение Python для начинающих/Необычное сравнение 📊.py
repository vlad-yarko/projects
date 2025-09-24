n1 = input().lower()
n2 = input().lower()
f1 = ""
f2 = ""
for i in n1:
    if i.isalpha():
        continue
    else:
        f1 += i
for j in n2:
    if j.isalpha():
        continue
    else:
        f2 += j
if f1 == f2:
    print("YES")
else:
    print("NO")

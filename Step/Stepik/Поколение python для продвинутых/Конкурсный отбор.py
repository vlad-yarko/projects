tup1 = ()
tup2 = ()
for i in range(int(input())):
    x = input().split()
    if x[1] > "3":
        tup2 += x,
    tup1 += x,

for i in tup1:
    print(*i)
print()
for j in tup2:
    print(*j)

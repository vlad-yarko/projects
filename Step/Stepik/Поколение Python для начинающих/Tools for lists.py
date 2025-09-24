arr = []
arr1 = []
n = input()
for i in n:
    arr.append(i)
    arr1.append(int(i))
count = 1
for k in arr1:
    count *= k

s = sum(arr1)
l = len(arr)
h = count
p = s / l
f = arr1[0]
j = arr1[-1]
t = f + j
print(s, l, h, p, f, t, sep="\n")

n,sm,kol,pr = int(input()),0,0,1
np = n % 10
while n != 0:
    sm += n % 10
    kol +=1
    pr *= n % 10
    n1 = n
    n = n // 10
print(sm,kol,pr,sm/kol,n1,n1+np,sep='\n')
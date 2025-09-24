text = input().lower().split()
d = {}
lst = []
for i in text:
    d[i] = d.get(i, 0) + 1
    lst.append(str(d[i]))
print(' '.join(lst))
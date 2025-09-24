lst = []
s = set()
a = input().split()
for i in a:
    ln = len(s)
    s.add(int(i))
    if len(s) == ln:
        lst.append("YES")
    else:
        lst.append("NO")
print("\n".join(lst))

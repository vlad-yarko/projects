a = set(input().split())
b = set(input().split())
c = set(input().split())
abc1 = a & b & c
abc = a.union(b).union(c)
abc.difference_update(abc1)
print(*sorted(map(int, abc)))
n = input().split()
n1 = []
for i in n:
    n1.append(int(i))
min_index = n1.index(min(n1))
max_index = n1.index(max(n1))
min_value = min(n1)
max_value = max(n1)
# n1.insert(min_index, max_value)
# n1.remove(min_value)
# n1.insert(max_index, min_value)
# n1.remove(max_value)

n1[min_index] = max_value
n1[max_index] = min_value

print(*n1)
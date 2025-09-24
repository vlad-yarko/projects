n = int(input())
m = int(input())
matrix = [[int(j) for j in input().split()] for i in range(n)]
max_element = max([max(lst) for lst in matrix])
for i in range(n):
    if max_element in matrix[i]:
        print(f"{i} {matrix[i].index(max_element)}")
        break

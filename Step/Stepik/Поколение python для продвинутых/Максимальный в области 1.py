n = int(input())
matrix = [[int(elem) for elem in input().split()] for i in range(n)]
main_diagonal = []
for ind, lst in enumerate(matrix):
    for ind1, elem in enumerate(lst):
        if ind1 <= ind:
            main_diagonal.append(elem)
        else:
            break
print(max(main_diagonal))





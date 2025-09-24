n = int(input())
matrix = [[int(elem) for elem in input().split()] for i in range(n)]
main_diagonal = []
for i in range(n):
    for j in range(n):
        if j <= i and j <= n - i - 1 or j >= i and j >= n - i - 1:
            main_diagonal.append(matrix[i][j])
        else:
            break
print(max(main_diagonal))


n = int(input())
matrix = [[int(elem) for elem in input().split()] for i in range(n)]
main_diagonal = []
for ind, lst in enumerate(matrix):
    for ind1, elem in enumerate(lst):
        if ind1 <= ind and ind1 <= n - ind - 1 or ind1 >= ind and ind1 >= n - ind - 1:
            main_diagonal.append(elem)
        else:
            break
print(max(main_diagonal))










n = int(input())
matrix = [list(map(int, input().split())) for i in range(n)]
arithmetic_mean = [sum(elem) / len(elem) for elem in matrix]
good_matrix = [len([matrix[i][j] for j in range(n) if matrix[i][j] > arithmetic_mean[i]]) for i in range(n)]
print(*good_matrix, sep='\n')
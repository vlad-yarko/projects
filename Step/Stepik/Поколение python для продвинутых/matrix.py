m, n = 3, 4
matrix = [[input() for _ in range(n)] for _ in range(m)]
for row in range(m):
    for column in range(n):
        print(matrix[row][column].rjust(4, '|').ljust(5, '|'), end='  ')
    print()

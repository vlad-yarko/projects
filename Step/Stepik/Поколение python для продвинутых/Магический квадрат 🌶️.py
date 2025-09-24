n = int(input())
matrix = [list(map(int, input().split())) for i in range(n)]

all_numbers = set(range(1, n ** 2 + 1))
all_numbers1 = set()

flag = 'NO'

strings = 0
columns = 0
main_diagonal = 0
side_diagonal = 0

for i in range(n):
    string = sum(matrix[i])
    main_diagonal += matrix[i][i]
    side_diagonal += matrix[i][n - i - 1]
    column = 0

    for j in range(n):
        column += matrix[j][i]
        all_numbers1.add(matrix[i][j])

    strings += string
    columns += column

if (columns / n == column
        and strings / n == string
        and main_diagonal == side_diagonal
        and all_numbers == all_numbers1):
    flag = 'YES'

print(flag)


n = int(input())
matrix = [list(map(int, input().split())) for i in range(n)]
all_numbers, all_numbers1, flag = set(range(1, n ** 2 + 1)), set(), 'NO'
strings = columns = main_diagonal = side_diagonal = 0
for i in range(n):
    string, column = sum(matrix[i]), 0
    main_diagonal += matrix[i][i]
    side_diagonal += matrix[i][n - i - 1]
    for j in range(n):
        column += matrix[j][i]
        all_numbers1.add(matrix[i][j])
    strings += string
    columns += column
print("YES" if columns / n == column and strings / n == string and main_diagonal == side_diagonal and all_numbers == all_numbers1 else flag)

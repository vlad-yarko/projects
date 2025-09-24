column, number = input()
number = int(number)- 1
columns = {
    'a': 0,
    'b': 1,
    'c': 2,
    'd': 3,
    'e': 4,
    'f': 5,
    'g': 6,
    'h': 7
}
matrix = [['.'] * 8 for i in range(8)]
matrix.reverse()
matrix[number][columns[column]] = 'N'
for i in range(8):
    for j in range(8):
        if (number - j) * (columns[column] - i) == 2\
                or (number - j) * (columns[column] - i) == -2:
            matrix[j][i] = '*'
matrix.reverse()
for i in range(8):
    print(*matrix[i])
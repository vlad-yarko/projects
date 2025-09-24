name_of_file = input()
file = open(name_of_file, 'r')
for row in file.readlines():
    print(row.rstrip())

file.close()
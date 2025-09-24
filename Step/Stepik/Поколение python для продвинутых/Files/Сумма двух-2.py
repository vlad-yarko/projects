file = open('nums.txt', 'r', encoding='utf-8')
print(sum([sum(map(int, row.split())) for row in file.readlines()]))
file.close()

# ИЛИ

file = open('nums.txt', 'r', encoding='utf-8')
print(sum(map(int, file.read().split())))
file.close()





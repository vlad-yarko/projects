with (open('class_scores.txt', 'r', encoding='utf-8') as file1,
    open('new_scores.txt', 'w', encoding='utf-8') as file2):
    for line in file1:
        new_line = line.rstrip().split()
        score = int(new_line[1]) + 5
        if score > 100:
            score = score - (score - 100)
        new_line[1] = str(score)
        print(*new_line, file=file2)

#

with (open('class_scores.txt', 'r', encoding='utf-8') as file1,
    open('new_scores.txt', 'w', encoding='utf-8') as file2):
    print(*[line.split()[0] + ' ' + str(int(line.split()[1]) + 5) if int(line.split()[1]) + 5 < 101 else line.split()[0] + ' ' + str(int(line.split()[1]) + 5 - (int(line.split()[1]) + 5 - 100)) for line in file1], sep='\n', file=file2)
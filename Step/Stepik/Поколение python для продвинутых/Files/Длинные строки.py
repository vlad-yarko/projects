with open('lines.txt', 'r', encoding='utf-8') as file:
    max_len = len(max(file.readlines(), key=len))
    file.seek(0)
    for line in file.readlines():
        if len(line) == max_len:
            print(line.rstrip())
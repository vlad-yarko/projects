with open('data.txt', encoding='utf-8') as file:
    all_lines = [line.rstrip() for line in file.readlines()]
    all_lines.reverse()
    for line in all_lines:
        print(line)
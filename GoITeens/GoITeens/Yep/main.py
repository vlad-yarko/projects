with open('input.txt', 'r') as file, open('output.txt', 'w') as file_output:
    all_lines = []
    for line in file.readlines():
        if line not in all_lines or line == '\n':
            print(line.rstrip(), file=file_output)
            all_lines.append(line)
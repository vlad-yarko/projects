with open('file.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()
    count_words = 0
    count_chars = 0
    for line in lines:
        count_words += len(line.split())
        for char in line:
            if 97 <= ord(char.lower()) <= 122:
                count_chars += 1
    print('Input file contains:', f'{count_chars} letters', f'{count_words} words', f'{len(lines)} lines', sep='\n')
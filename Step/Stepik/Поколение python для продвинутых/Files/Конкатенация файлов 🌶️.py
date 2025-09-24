files = [input() for i in range(int(input()))]
with open('output.txt', 'w', encoding='utf-8') as main_file:
    for file in files:
        with open(file, 'r', encoding='utf-8') as f:
            print(f.read(), end='', file=main_file)
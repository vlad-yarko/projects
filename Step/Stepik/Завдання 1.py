# Відкриваємо файл
with open("input.txt", encoding='utf-8') as file, open('output.txt', 'w', encoding='utf-8') as file_output:
    # Отримуємо данні з файлу та перевертажмо їх
    all_lines = file.readlines()
    all_lines.reverse()
    print(*all_lines, file=file_output)


with open('data.txt', 'r', encoding='utf-8') as file, open('data.txt', 'r+', encoding='utf-8') as file_out:
    # В одну строку дістав всі строки з файлу і в циклі додаю до нового списку строку якщо вона не є пустою,
    # і потім просто перезаписую файл
    good_lines = [line for line in file.readlines() if line.strip() != '']
    print(*good_lines, file=file_out)
def is_file_not_empty(path: str) -> bool:
    with open(path, 'r', encoding='utf-8') as file:
        # Беру першу строку з файлу, і якщо вона не пуста після видалення пробілу і знаку переносу, то означає що файл нам підходить
        line = file.readline()
        return bool(line.strip())


print(is_file_not_empty('data.txt'))
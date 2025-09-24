# Завдання 1
clients = [
 ['White House', 'Іванов', 3],
 ['Shelter', 'Іванова', 5],
 ['Верховина', 'Іванова', 5],
 ['Буковель', 'Іванова', 5],
 ['Буковель', 'Nike pro', 7]
]

tourists = {}
for client in clients:
    tourists[client[0]] = tourists.get(client[0], 0) + client[2]
print(tourists)

# Завдання 2
string = input()
# Робимо список в якому знаходяться всі символи рядку в алфавітному порядку
all_symbols = sorted(set(string.replace(' ', '')))
# Робимо словник з буквою і їєю кількістю в рядку
symbols_d = {char: string.count(char) for char in all_symbols}
three_mx = []
# Створюємо копію списка з значеннями словника і робимо список з трьох максимальних каунтів в строці
all_values = list(symbols_d.values())
for i in range(3):
    mx_count = max(all_values)
    three_mx.append(mx_count)
    all_values.remove(mx_count)
three_chars = []
# Робимо список в який записуєм 3 максимальні елементи
for char in symbols_d:
    if symbols_d[char] in three_mx:
        three_chars.append(char)
        three_mx.remove(symbols_d[char])

print(three_chars)

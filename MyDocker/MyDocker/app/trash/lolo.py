from re import IGNORECASE, compile, findall, match

second = """
ARCTERYX FLEECE JACKET

♻️ Вживана річ

Розмір по бірці:
Розмір фактичний: L
Параметри моделі: 176см 70кг

плечі 
рукав 81 ВІД ШИЇ
груди 57
спина 70

Ціна: 2444 грн
(ціна буде знижуватись кожне оновлення , допоки річ не куплять)

Купити: @zycsel
"""
#
pattern2 = compile(
    r"\n?(\w[^\n]+)\n{2}...?(\w[^\n]+)\n{2}[\w ]+: ?([\w]*)\n(\w[^\n]*)\n(\w[^\n]*)\n{2}(\w[^\n]*)\n(\w[^\n]*)\n(\w[^\n]*)\n(\w[^\n]*)\n{2}\w[^:]+..(\w[^\n]+)")

product = pattern2.match(second)

print(product)
print(product.group(1))
print(product.group(2))
print(product.group(3))
print(product.group(4))
print(product.group(5))
print(product.group(6))
print(product.group(7))
print(product.group(8))
print(product.group(9))
print(product.group(10))
first = """
‼️ПРОДАНО‼️

CP COMPANY GOGGLE BEANIE

♻️ Вживана річ (кілька виходів)

Розмір по бірці: UNI
Розмір фактичний: на стандартну голову

Ціна: 3999 грн

‼️ПРОДАНО‼️
"""

first = """
‼️ПРОДАНО‼️

CP COMPANY GOGGLE BEANIE

♻️ Вживана річ (кілька виходів)

Розмір по бірці: UNI
Розмір фактичний: на стандартну голову

Ціна: 3999 грн

‼️ПРОДАНО‼️
"""

second = """
ARCTERYX FLEECE JACKET

♻️ Вживана річ

Розмір по бірці: 
Розмір фактичний: L
Параметри моделі: 176см 70кг

плечі 
рукав 81 ВІД ШИЇ
груди 57
спина 70

Ціна: 2444 грн
(ціна буде знижуватись кожне оновлення , допоки річ не куплять)

Купити: @zycsel
"""

third = """
‼️ПРОДАНО‼️

STONE ISLAND CARGO PANTS

♻️ Вживана річ

Розмір по бірці: 33
Розмір по факту: M-L
Параметри моделі: 176см 70кг

Напівпояс 46
Стегно 33
Довжина 105
На виході 19

Ціна: 4555 грн
Без патчу на 700 грн дешевше

‼️ПРОДАНО‼️
"""

pattern1 = compile(
        r"\n?..?(ПРОДАНо)..?\s{2}(\w[^\n]+)\s{2}...?(\w[^\n]+)\n{2}\w[^:]+..(\w[^\n]+)\n\w[^:]+..(\w[^\n]*)\n{2}[^:]+..(\w[^\n]+)",
        IGNORECASE)
    is_not_available_pattern = compile(r"\n?..?(ПРОДАНо)..?", IGNORECASE)
    if is_not_available_pattern.match(first).group(1):
        product = pattern1.match(first)
        print(product.group(1))
        print(product.group(2))
        print(product.group(3))
        print(product.group(4))
        print(product.group(5))
        print(product.group(6))
    else:
        pass


a = """
🔹 Нова річ

Розмір по бірці: M
Розмір по факту: M
Параметри моделі: 177см 80кг

Напівпояс 42-47
Стегно 32
Довжина 108
На виході 17

Ціна: 3555 грн
"""
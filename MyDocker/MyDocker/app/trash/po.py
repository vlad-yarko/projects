from re import findall, compile, IGNORECASE
#
# text = "!!Soled!!, Google, GoooGle, Goooooooogle"
#
# print(findall(r"o{,3}?", text))


first = """
‼️ПРОДАНО‼️

CP COMPANY GOGGLE BEANIE

♻️ Вживана річ (кілька виходів)

Розмір по бірці: UNI
Розмір фактичний: на стандартну голову

Ціна: 3999 грн

‼️ПРОДАНО‼️
"""

pattern = compile(r"\n?..?(ПРОДАНо)..?\s{2}(\w[^\n]+)\s{2}...?(\w[^\n]+)\n{2}\w[^:]+..(\w[^\n]+)\n\w[^:]+..(\w[^\n]*)\n{2}[^:]+..(\w[^\n]+)", IGNORECASE)

product = pattern.match(first)

print(product.group(1))
print(product.group(2))
print(product.group(3))
print(product.group(4))
print(product.group(5))
print(product.group(6))

print('---')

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

prodano = r"..?(ПРОДАНо)..?\s{2}"
title = r"([\w ,()-][^\n]+)\s{2}"
state = r".. ?([\w ,()-][^\n]+)\n{2}"
size = r"[\w ,()-]+: ?([\w ,()-]*)"
add_size = r"([\w ,()-][^\n]*)"
price = r"\n{2}[\w ,()-][^:]+..([\w ,()-][^\n]+)"

pattern2 = compile(r"\n?" + title + state + size + r"\n" + add_size + r"\n" + add_size + r"\n{2}" + add_size + r"\n" + add_size + r"\n" + add_size + r"\n" + add_size + price, IGNORECASE)


product2 = pattern2.match(second)

print(product2.group(1))
print(product2.group(2))
print(product2.group(4))
print(product2.group(5))
a = product2.group(6)
print(product2.group(7))
print(product2.group(8))
print(product2.group(9))
print(product2.group(10))
print(a)
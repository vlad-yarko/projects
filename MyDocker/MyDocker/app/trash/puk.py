from re import compile, IGNORECASE

first = """
‼️ПРОДАНО‼️

CP COMPANY GOGGLE BEANIE

♻️ Вживана річ (кілька виходів)

Розмір по бірці: UNI
Розмір фактичний: на стандартну голову

Ціна: 3999 грн

‼️ПРОДАНО‼️
"""


# pattern1 = compile(
#     r"\n?..?(ПРОДАНО)..?\s{2}([\w ,()-][^\n]+)\s{2}.. ?([\w ,()-][^\n]+)\n{2}[\w ,()-][^:]+..([\w ,()-][^\n]+)\n[\w ,()-][^:]+..([\w ,()-][^\n]*)\n{2}[\w ,()-][^:]+..([\w ,()-][^\n]+)",
#     IGNORECASE)

prodano = r"..?(ПРОДАНо)..?\s{2}"
title = r"([\w ,()-][^\n]+)\s{2}"
state = r".. ?([\w ,()-][^\n]+)\n{2}"
size = r"[\w ,()-]+: ?([\w ,()-]*)"
add_size = r"([\w ,()-][^\n]*)"
price = r"\n{2}[\w ,()-][^:]+..([\w ,()-][^\n]+)"

pattern1 = compile(r"\n?" + prodano + title + state + size + r"\n" + add_size + price, IGNORECASE)


a = pattern1.match(first)

print(a.group(1))
print(a.group(2))
print(a.group(3))
print(a.group(4))
print(a.group(5))




from re import IGNORECASE, compile

prodano = r"..?(ПРОДАНо)..?\s\s?"
title = r"([\w ,()-][^\n]+)\s{2}"
state = r".. ?([\w ,()-][^\n]+)\n{2}"
size = r"[\w ,()-\\]+: ?([\w ,()-\\]*)"
add_size = r"([\w ,()-][^\n]*)"
five_add_size = r"([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)"
four_add_size = r"([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)"
double_add_size = r"([\w ,()-][^\n]*(?:\n[\w ,()-][^\n]*)?)"
double_add_size_price = r"\n{2}([\w ,()-]+(?:\n[\w+,()-]+)?)"
price = r"\n{2}[\w ,()-][^:]+..([\w ,()-][^\n]+)"

pattern2 = compile(r"\n?" + title + state + size + r"\n" + double_add_size + r"\n{2}" + four_add_size + price, IGNORECASE)


text = """
C.P COMPANY HOODIE 

♻️ Вживана річ

Розмір по бірці: S
Розмір фактичний: S

плечі 44
рукав 60
груди 50
спина 60

Ціна: 3333 грн

Купити: @zycsel
"""

product = pattern2.match(text)

print(product.group(1))
print(product.group(2))
print(product.group(3))
print(product.group(4))
print(product.group(5))
print(product.group(6))
print(product.group(7))
print(product.group(8))
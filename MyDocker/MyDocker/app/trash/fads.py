from re import compile, IGNORECASE

prodano = r"..?(ПРОДАНо)..?\s{2}"
title = r"([\w ,()-][^\n]+)\s{2}"
state = r".. ?([\w ,()-][^\n]+)\n{2}"
size = r"[\w ,()-\\]+: ?([\w ,()-\\]*)"
add_size = r"([\w ,()-][^\n]*)"
five_add_size = r"([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)"
four_add_size = r"([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)"
double_add_size = r"([\w ,()-][^\n]*)\n([\w ,()-][^\n]*)"
double_add_size_price = r"\n{2}([\w ,()-]+(?:\n[\w+,()-]+)?)"
price = r"\n{2}[\w ,()-][^:]+..([\w ,()-][^\n]+)"

pattern10 = compile(r"\n?" + prodano + title + state + size + price + double_add_size_price, IGNORECASE)


text = """
‼️ПРОДАНО‼️

CALVIN KLEIN 6 PACK CREW SOCKS

🔹 Нова річ

Розміри: ONE\\SIZE

Ціна: 999 грн

в комплекті 6 одиниць
сірі+білі+чорні+сірі+білі+чорні

‼️ПРОДАНО‼️
"""

product = pattern10.match(text)

print(product)
print(product.group(1))
print(product.group(2))
print(product.group(3))
print(product.group(4))
print(product.group(5))
print(product.group(6))
# print(product.group(1))
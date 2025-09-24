from re import compile, IGNORECASE

text = """
DICKIES BEANIE

🔹 Нова річ

Розмір: ONE/SIZE

Стара ціна: 888 грн
Акційна ціна: 666 грн

Купити: @zycsel
"""


pattern9 = compile(r"\n?([\w ,()-][^\n]+)\n{2}.. ?([\w ,()-][^\n]+)\n{2}[\w ,()-]+: ?([\w ,()-\\]*)\n{2}[\w ,()-\\][^:]+..([\w ,()-][^\n]+)\n{2}([\w ,()-]+(?:\n[\w+,()-]+)?)", IGNORECASE)


product = pattern9.match(text)

print(product.group(1))
print(product.group(2))
print(product.group(3))
print(product.group(4))
print(product.group(5))
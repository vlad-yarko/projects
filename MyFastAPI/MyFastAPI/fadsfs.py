from re import compile, search, IGNORECASE


text = """
CP COMPANY BUM BAG

🔹 Нова річ

Розмір по бірці: one|size
Розмір фактичний: one|size

Ціна 6666 грн

Купити: @zycsel
"""

prodano = r"..?(ПРОДАНо)..?\s\s?"

title_ = r"([\w ,()-|][^\n]+)\s{2}"

state_ = r".. ?([\w ,()-|][^\n]+)\n{2}"

size_ = r"[\w ,()-\\|]+: ?([\w ,()-\\|]*)"

add_size = r"([\w ,()-|][^\n]*)"

five_add_size = r"([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)"

four_add_size = r"([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)"

double_add_size = r"([\w ,()-|][^\n]*(?:\n[\w ,()-][^\n]*)?)"

double_add_size_price = r"\n{2}([\w ,()-|]+(?:\n[\w+,()-]+)?)"

price_ = r"\n{2}[\w ,()-][^: ]+..([\d ,\.\()-|]+)\s?(\w[^\n]+)"

discount_price_ = r"\n?Акційна ціна\s?:\s?([\d\.\-()|]*)\w*\n?"

add_description_ = r"\s?(Без патчу[\w \d|,\.\][^\n]*)"

pattern3 = compile(r"\n?" + title_ + state_ + size_ + r"\n" + double_add_size + price_, IGNORECASE)


product = pattern3.match(text)


print(product)

title = product.group(1)
condition = product.group(2)
size = product.group(3)
description = product.group(4)
original_price = product.group(5)
currency = product.group(6)

print(title)
print(condition)
print(size)
print(description)
print(original_price)
print(currency)
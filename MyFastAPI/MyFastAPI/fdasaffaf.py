from re import compile, search, match, IGNORECASE


prodano = r"..?(ПРОДАНо)..?\s\s?"

title_ = r"([\w ,()-|][^\n]+)\s{2}"

state_ = r".. ?([\w ,()-|][^\n]+)\n{2}"

size_ = r"[\w ,()-\\|]+: ?([\w ,()-\\|][^\n]*)"

add_size = r"([\w ,()-|][^\n]*)"

five_add_size = r"([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)"

four_add_size = r"([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)"

double_add_size = r"([\w ,()-|][^\n]*(?:\n[\w ,()-][^\n]*)?)"

double_add_size_price = r"\n{2}([\w ,()-|]+(?:\n[\w+,()-]+)?)"

price_ = r"\n{2}[\w ,()-][^:]+..([\d ,\.\()-|]+)\s?(\w[^\n]+)"

discount_price_ = r"\n?Акційна ціна\s?:\s?([\d\.\-()|]*)\w*\n?"

add_description_ = r"\s?(Без патчу[\w \d|,\.\][^\n]*)"


new_size = r"\w+[^\n]([\w ()\.\|,]+\n(?:[\w ()\.\|,]+)?)"


pattern7 = compile(r"\n?" + title_ + state_ + new_size + price_, IGNORECASE)



text = """
NEW BALANCE M990NV6

🔹 Нова річ

Розміри: 
43 (27.5 см)

Стара ціна: 5999 грн
Акційна ціна: 5555 грн

Купити: @zycsel
"""



product = pattern7.search(text)


title = product.group(1)
condition = product.group(2)
size = product.group(3)
original_price = product.group(4)
currency = product.group(5)

print(title)
print('----')
print(condition)
print('------')
print(size)
print('------')
print(original_price)
print(currency)
# print('------')
# print(currency)
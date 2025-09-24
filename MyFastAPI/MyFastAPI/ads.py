from re import compile, search, match, IGNORECASE




prodano = r"..?(ПРОДАНо)..?\s\s?"

title_ = r"([\w ,()-|][^\n]+)\s{2}"

state_ = r".. ?([\w ,()-|][^\n]+)\n{2}"

size_ = r"[\w ,()-\\|]+: ?([\w ,()-\\|]*)"

add_size = r"([\w ,()-|][^\n]*)"

five_add_size = r"([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*(?:\n{2}([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)?(?:\n{2}([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)?)(?:\n{2}([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)?)"

four_add_size = r"([\w ,()-|][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*\n[\w ,()-][^\n]*)"

double_add_size = r"([\w ,()-|][^\n]*(?:\n[\w ,()-][^\n]*)?)"

double_add_size_price = r"\n{2}([\w ,()-|]+(?:\n[\w+,()-]+)?)"

price_ = r"\n{2}[\w ,()-][^:]+..([\d ,\.\()-|]+)\s?(\w[^\n]+)"

discount_price_ = r"\n?Акційна ціна\s?:\s?([\d\.\-()|]*)\w*\n?"

add_description_ = r"\s?(Без патчу[\w \d|,\.\][^\n]*)"

new_size = r"\w+[^\n]([\w ()\.\|,]+\n(?:[\w ()\.\|,]+)?)"


pattern4 = compile(r"\n?" + title_ + state_ + size_ + r"\n\n?" + double_add_size + price_, IGNORECASE)

pattern7 = compile(r"\n?" + title_ + state_ + price_[5:], IGNORECASE)


text1 = """
ARCTERYX BEANIE

♻️ Вживана річ

Розмір по бірці: 
Розмір фактичний: на невелику-середню голову

Ціна: 999 грн

Купити: @zycsel
"""

text2 = """
CP COMPANY WOOL GOGGLE BEANIE

♻️ Вживана річ

Розмір по бірці: ONESIZE
Розмір фактичний: на середню голову

Ціна: 2999 грн

Купити: @zycsel
"""

product1 = pattern4.search(text1)
product2 = pattern4.search(text2)

# print(product1)
print(product2)
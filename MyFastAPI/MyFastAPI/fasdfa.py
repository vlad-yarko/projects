from re import search, IGNORECASE

discount_price_ = r"\n?Акційна ціна\s?:\s?(\d*)\w*\n?"

add_description_ = r"(\s?Без патчу[\w \d][^\n]*)"

text = """
❌ПРОДАНО❌
STONE ISLAND GARMENT DYED DOWN JACKET
CP COMPANY YELLOW HOODIE  

♻️ Вживана річ

Розмір по бірці: M
Розмір фактичний: M
Параметри моделі: 176см 70кг

плечі 47
рукав 67
груди 56
спина 69

Стара ціна: 3333 грн
Акційна ціна: 2999 грн

Купити: @zycsel
"""

discounted_price = "JOJO"
discounted = "JOJO"
description = "JOJO"


if d := search(discount_price_, text, IGNORECASE):
    discounted_price = d.group(1)
    discounted = True
if add_desc := search(add_description_, text, IGNORECASE):
    description = add_desc.group(1)


print(discounted_price)
print(discounted)
print(description)

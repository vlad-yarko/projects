from re import compile, IGNORECASE


title_ = r"..?([\w ,()-][^\n]+)\s{2}"

size_ = r"[\w ,()-\\]+: ?([\w ,()-\\]*)\n"

add_size = r"([\w ,()-][^\n]*)\n"

price_ = r"[\w ,()-][^:]+..([\w ,()-][^\n]+)"



text = """
▪️Brunello Cucinelli

Двосторонній бомбер 🔥
Розмір: XL 
Ціна: 8.500 грн


📦🇺🇦Доставка в Україну БЕЗКОШТОВНА (5-7 робочих днів)
📦🇪🇺Доставка по Європі 1-5 днів

💶 Варіанти оплати:
Монобанк, PayPal, USDT, Рахунок Sparkasse 

Для замовлення писати сюди👇🏻
@luxurybuyer_dasha 
@denyszinchenko
"""

pattern1 = compile(r"\n?" + title_ + add_size + size_ + price_, IGNORECASE)

product = pattern1.match(text)

print(product.group(1))
print(product.group(2))
print(product.group(3))
print(product.group(4))
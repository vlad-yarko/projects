from re import search, IGNORECASE, compile

title_ = r"..?([\w ,()-][^\n]+)\s\s?(?:❌?\w{0,7}❌?)?\s\s?"

size_ = r"[\w ,()-\\]+: ?([\w ,()-\\]*)\n\n?"

add_size = r"([\w ,()-][^\n]*)\n\n?"

price_ = r"[\w ,()-][^:]+..([\d ,\.\()-][^\n]+)"

delivery_ = r"(📦🇺🇦Доставка в Україну БЕЗКОШТОВНА \(5-7 робочих днів\)\n?📦🇪🇺Доставка по Європі 1-5 днів)"
pay_ = r"💶? ?Варіанти оплати:\s?\s?([\w ,][^\n]*)"


pattern2 = compile(r"\n?" + title_ + size_ + price_, IGNORECASE)


text = """
▪️Stone Island 

❌ПОДАНО❌

Розмір: M
Ціна: 7.200


📦🇺🇦Доставка в Україну БЕЗКОШТОВНА (5-7 робочих днів)
📦🇪🇺Доставка по Європі 1-5 днів

💶 Варіанти оплати:
Монобанк, PayPal, USDT, Рахунок Sparkasse 

Для замовлення писати сюди👇🏻
@luxurybuyer_dasha 
@denyszinchenko
"""


product = pattern2.match(text)


print(product)
from re import search, IGNORECASE

text = """
▪️STONE ISLAND 
VINTAGE 1995

Розмір: L-ХL
Ціна: 5.800 (є нюанс) 

📦🇺🇦Доставка в Україну БЕЗКОШТОВНА (5-7 робочих днів)
📦🇪🇺Доставка по Європі 1-5 днів

💶 Варіанти оплати:
Монобанк, PayPal, USDT, Рахунок Sparkasse 

Для замовлення писати сюди👇🏻
@luxurybuyer_dasha 
@denyszinchenko
"""


# group = search(r'([\w ,()-\\|][^\n]+)', text, IGNORECASE)
group = search(r'ціна[\w ]*:? ?([\w\d ,()-\\|][^\n]*)', text, IGNORECASE)

print(group.group(1))

from re import search, IGNORECASE

text = """
▪️Stone Island 
❌ПРОДАНО❌
Розмір: S
Ціна: 7.200


📦🇺🇦Доставка в Україну БЕЗКОШТОВНА (5-7 робочих днів)
📦🇪🇺Доставка по Європі 1-5 днів

💶 Варіанти оплати:
Монобанк, PayPal, USDT, Рахунок Sparkasse 

Для замовлення писати сюди👇🏻
@luxurybuyer_dasha 
@denyszinchenko
"""

delivery_ = r"(📦🇺🇦Доставка в Україну БЕЗКОШТОВНА \(5-7 робочих днів\)\n?📦🇪🇺Доставка по Європі 1-5 днів)"



delivery_options = "JOJO"

if deliv := search(delivery_, text, IGNORECASE):
    delivery_options = deliv.group(1)


print(delivery_options)
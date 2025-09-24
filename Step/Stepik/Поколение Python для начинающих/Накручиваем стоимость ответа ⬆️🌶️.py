n = input()
total = 0
total1 = 0
chars1 = ("eyopaxcETOPAHXCBM")
chars2 = ("еуорахсЕТОРАНХСВМ")
for i in n:
    total += ord(i) * 3
    if i in chars1:
        ind = chars1.index(i)
        new = chars2[ind]
        total1 += ord(new) * 3
    else:
        total1 += ord(i) * 3

print(
    f"Старая стоимость: {total}🐝",
    f"Новая стоимость: {total1}🐝",
    sep="\n"
)

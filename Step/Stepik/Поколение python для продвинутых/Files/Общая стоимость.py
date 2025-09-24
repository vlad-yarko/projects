file = open('prices.txt', 'r', encoding='utf-8')
all_prices = []
for order in file.readlines():
    info = order.split()
    sum_of_order = int(info[-2]) * int(info[-1])
    all_prices.append(sum_of_order)
print(sum(all_prices))
file.close()
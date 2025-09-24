import requests
import time
import datetime

bitcoin = []
times = []

url = "https://api.binance.com/api/v3/ticker/price"

for i in range(10):
    price = requests.get(url, params={"symbol":"BTCUSDT"})
    done_price = float(price.json()["price"])
    done_price = round(done_price)
    bitcoin.append(done_price)
    op = datetime.datetime.now().strftime('%H:%M:%S')
    times.append(op)
    time.sleep(1)

all_prices = '\n'.join(f"Price of bitcoin for {time}: {price}" for time, price in zip(times, bitcoin))


print(all_prices)

min_price = min(bitcoin)
max_price = max(bitcoin)
averege_price = sum(bitcoin) / len(bitcoin)
deffrence = max_price - min_price

print(f"Min price of bitcoin :{min_price}")
print(f"Max price of bitcoin : {max_price}")
print(f"Average price of bitcoin : {averege_price}")
print(f"Difference between price: {float(deffrence)}")


from binance.async_client import AsyncClient
import numpy as np
import pandas as pd

import asyncio
import pprint

asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

BASE_AMOUNT = 10


client = AsyncClient(
    api_key='zcyBaLNMZDwvGwiXLJy3igwQwuO5jdUM2yvNQCZPLqbGIJOeW9QLkQElJNhtXcp1',
    api_secret='CqCtK48beSkxuvf0Gowe0Kocg0oxM3IG2aYI31Y3gYzlhIzRDwtQglauDtAandlp',
    testnet=True
)


async def get_balance_usdt():
    balance_data = await client.get_asset_balance(asset='USDT')
    balance = float(balance_data['free']) if balance_data else 0.0
    print(f'Balance USDT - {balance}')
    return balance


async def get_balance_btc():
    balance_data = await client.get_asset_balance(asset='BTC')
    balance = float(balance_data['free']) if balance_data else 0.0
    print(f'Balance BTC - {balance}')
    return balance


async def buy_btc(amount):
    balance = await get_balance_usdt()
    if balance >= amount:
        await client.order_market_buy(
            symbol='BTCUSDT',
            quoteOrderQty=amount
        )
        print('Buy BTC')
    else:
        print('Not enough balance to buy BTC')


async def sell_btc(amount):
    balance = await get_balance_btc()
    if balance >= amount:
        await client.order_market_sell(
            symbol='BTCUSDT',
            quantity=amount
        )
        print('Sell btc')
    else:
        print('Not enough balance to sell BTC')


async def algorithm(prev):
    candles = await client.futures_klines(
        symbol='BTCUSDT',
        interval='1m',
        limit=1
    )
    df = pd.DataFrame(candles, columns=['time', 'open', 'high', 'low', 'close', 'volume',
                                           'close_time', 'quote_volume', 'trades',
                                           'taker_base_vol', 'taker_quote_vol', 'ignore'])
    df['current'] = pd.to_numeric(df['close'].iloc[-1])

    current = df['current'].iloc[-1]

    print('Close', df['close'].iloc[-1])
    # pprint.pprint(candles, indent=4)
    print('-------------------------------------------------------------------------')

    if prev > current:
        await buy_btc(10)
    elif prev < current:
        await sell_btc(0.0001)
    print(f'Current - {current}')
    return current


async def main():
    prev = 1
    while True:
        prev = await algorithm(prev)
        print(f'Prev - {prev}')
        await asyncio.sleep(1)


if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
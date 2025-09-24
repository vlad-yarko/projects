from pybit.unified_trading import HTTP

import time


session = HTTP(
    api_key='hMiElA6PsBgQOpssyf',
    api_secret='yHFrAGpV4Z8zoFRA4sQy3yyOTs58S0q1U0oD',
    testnet=True
)


def get_balance(coin):
    data = session.get_wallet_balance(accountType='UNIFIED')
    # coin_data = data.get('result').get('list')[0].get('coin')
    # coin_balance = coin_data.get(coin)
    # print(coin_balance)
    # return coin_balance
    # assets = {
    #     asset.get('coin'): float(asset.get('availableToWithdraw', '0.0'))
    #     for asset in data.get("result", {}).get('list', [])[0].get('coin', [])
    # }
    # print(assets)
    # print('-----------')
    print(data)


def sell_coin_spot(coin1: str, coin2: str, quantity=False):
    """
    :param coin1: coin to sell
    :param coin2: coin to take
    :param quantity: quantity of coin1
    :return:
    """
    balance = get_balance(coin1)
    if not quantity:
        quantity = balance
    if quantity > balance:
        print(f'Not enough {coin1} to sell')
        return
    session.place_order(
        category='spot',
        sybmol=coin1 + coin2,
        side='Sell',
        orderType='market',
        qty=quantity
    )


def buy_coin_spot(coin1: str, coin2: str, quantity=False):
    """
    :param coin1: coin to buy
    :param coin2: coin to give for coin1
    :param quantity: quantity of coin2
    :return:
    """
    balance = get_balance(coin1)
    if not quantity:
        quantity = balance
    if quantity > balance:
        print(f'Not enough {coin2} to buy')
        return
    session.place_order(
        category='spot',
        sybmol=coin1 + coin2,
        side='Buy',
        orderType='market',
        qty=quantity
    )


def main():
    while True:
        buy_coin_spot('BTC', 'USDT')
        time.sleep(1)
        sell_coin_spot('BTC', 'USDT')
        time.sleep(1)


# if __name__ == '__main__':
#     main()

get_balance('')
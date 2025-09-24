from pybit.unified_trading import WebSocket

import time


def main():
    ws = WebSocket(
        testnet=True,
        channel_type='spot',
        retries=1000
    )

    def handle_websocket(message):
        data = message.get("data")
        print(data['lastPrice'])
        print('-------------------------------------------------')

    ws.ticker_stream(
        symbol='SOLUSDT',
        callback=handle_websocket
    )

    while True:
        time.sleep(0.1)


if __name__ == '__main__':
    main()

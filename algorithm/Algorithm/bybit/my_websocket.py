from websocket import WebSocketApp

import json
import pprint


base_url = 'wss://stream.bybit.com/v5/public/spot'


def handle_message(ws, message):
    data = json.loads(message).get("data")
    print(data['lastPrice'])
    print('-------------------------------------------------')


def handle_error(ws, error):
    print(error)


def on_open(ws):
    payload = {
        "op": "subscribe",
        "args": ["tickers.SOLUSDT"]
    }
    ws.send(json.dumps(payload))
    print('Connection')


ws = WebSocketApp(
    url=base_url,
    on_message=handle_message,
    on_error=handle_error,
    on_open=on_open
)


ws.run_forever()

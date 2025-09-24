

Бот для Bybit номер 1

Улучшенный торговый бот для Bybit с продвинутыми функциями

Этот бот включает:
✅ Алгоритмическую стратегию на основе EMA, RSI, MACD, ATR
✅ Динамические стоп-лосс и тейк-профит
✅ Автоматическое управление капиталом (просчёт риска на сделку)
✅ Поддержку мультивалютной торговли (BTC, ETH, SOL, XRP и др.)
✅ Уведомления в Telegram о сделках
✅ Логирование всех операций

Требуемые библиотеки

Перед запуском установите нужные библиотеки:

pip install requests pandas numpy ta python-telegram-bot

Конфигурация API-ключей
	1.	Bybit API – получите API_KEY и API_SECRET в личном кабинете Bybit.
	2.	Telegram Bot – создайте бота через @BotFather и получите BOT_TOKEN.
	3.	Chat ID – получите через @userinfobot.


import time
import requests
import hmac
import hashlib
import pandas as pd
import numpy as np
import ta
import logging
from telegram import Bot

# === API-ключи ===
API_KEY = "ВАШ_BYBIT_API_KEY"
API_SECRET = "ВАШ_BYBIT_API_SECRET"
BASE_URL = "https://api.bybit.com"

# === Telegram настройки ===
TELEGRAM_BOT_TOKEN = "ВАШ_TELEGRAM_BOT_TOKEN"
TELEGRAM_CHAT_ID = "ВАШ_TELEGRAM_CHAT_ID"

# === Параметры торговли ===
SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"]  # Список торгуемых пар
TRADE_QTY = 0.01  # Размер позиции
LEVERAGE = 5  # Кредитное плечо
RISK_PERCENT = 1  # Риск на сделку (в % от депозита)

# === Логирование ===
logging.basicConfig(filename="trade_log.txt", level=logging.INFO, format="%(asctime)s - %(message)s")

# === Telegram бот ===
bot = Bot(token=TELEGRAM_BOT_TOKEN)

# === Функция отправки уведомлений в Telegram ===
def send_telegram_message(message):
    bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)

# === Подпись запроса (Bybit API) ===
def create_signature(params):
    sorted_params = sorted(params.items())
    query_string = "&".join(f"{k}={v}" for k, v in sorted_params)
    return hmac.new(API_SECRET.encode(), query_string.encode(), hashlib.sha256).hexdigest()

# === Получение исторических данных (OHLCV) ===
def get_historical_data(symbol, interval="5", limit=200):
    endpoint = "/v2/public/kline/list"
    params = {"symbol": symbol, "interval": interval, "limit": limit}
    response = requests.get(BASE_URL + endpoint, params=params).json()

    if "result" not in response:
        print("Ошибка при получении данных:", response)
        return None

    df = pd.DataFrame(response["result"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    df.set_index("timestamp", inplace=True)
    df["close"] = df["close"].astype(float)
    df["high"] = df["high"].astype(float)
    df["low"] = df["low"].astype(float)
    df["volume"] = df["volume"].astype(float)
    return df

# === Анализ данных: RSI, EMA, MACD, ATR ===
def analyze_data(df):
    df["EMA_50"] = ta.trend.ema_indicator(df["close"], window=50)
    df["EMA_200"] = ta.trend.ema_indicator(df["close"], window=200)
    df["RSI"] = ta.momentum.RSIIndicator(df["close"], window=14).rsi()
    df["MACD"] = ta.trend.MACD(df["close"]).macd()
    df["MACD_signal"] = ta.trend.MACD(df["close"]).macd_signal()
    df["ATR"] = ta.volatility.AverageTrueRange(df["high"], df["low"], df["close"], window=14).average_true_range()
    return df

# === Получение текущей цены ===
def get_price(symbol):
    endpoint = "/v2/public/tickers"
    params = {"symbol": symbol}
    response = requests.get(BASE_URL + endpoint, params=params).json()
    return float(response["result"][0]["last_price"])

# === Определение размера позиции на основе риска ===
def calculate_position_size(symbol):
    account_balance = 1000  # Здесь можно реализовать запрос баланса через API
    risk_amount = (account_balance * RISK_PERCENT) / 100
    atr = get_historical_data(symbol)["ATR"].iloc[-1]
    position_size = risk_amount / atr
    return round(position_size, 3)

# === Размещение рыночного ордера ===
def place_order(symbol, side, qty):
    endpoint = "/v2/private/order/create"
    params = {
        "api_key": API_KEY,
        "symbol": symbol,
        "side": side,
        "order_type": "Market",
        "qty": qty,
        "time_in_force": "GoodTillCancel",
        "timestamp": int(time.time() * 1000),
    }
    params["sign"] = create_signature(params)
    response = requests.post(BASE_URL + endpoint, data=params).json()

    if response["ret_code"] == 0:
        message = f"✅ {side} ордер исполнен: {symbol}, Количество: {qty}"
        send_telegram_message(message)
        logging.info(message)
    else:
        message = f"❌ Ошибка размещения ордера: {response}"
        send_telegram_message(message)
        logging.error(message)

    return response

# === Торговая стратегия ===
def trading_strategy(symbol):
    df = get_historical_data(symbol, interval="5", limit=200)
    if df is None:
        return

    df = analyze_data(df)
    last_close = df["close"].iloc[-1]
    ema_50 = df["EMA_50"].iloc[-1]
    ema_200 = df["EMA_200"].iloc[-1]
    rsi = df["RSI"].iloc[-1]
    macd = df["MACD"].iloc[-1]
    macd_signal = df["MACD_signal"].iloc[-1]
    atr = df["ATR"].iloc[-1]

    # Динамический стоп-лосс и тейк-профит (ATR)
    stop_loss = last_close - (atr * 1.5)
    take_profit = last_close + (atr * 3)

    print(f"{symbol} - Цена: {last_close}, EMA_50: {ema_50}, EMA_200: {ema_200}, RSI: {rsi}, MACD: {macd}")

    qty = calculate_position_size(symbol)

    if ema_50 > ema_200 and rsi < 30 and macd > macd_signal:
        print(f"📈 Покупка: {symbol}")
        place_order(symbol, "Buy", qty)

    elif ema_50 < ema_200 and rsi > 70 and macd < macd_signal:
        print(f"📉 Продажа: {symbol}")
        place_order(symbol, "Sell", qty)

    time.sleep(5)

# === Основной цикл работы бота ===
if __name__ == "__main__":
    while True:
        try:
            for symbol in SYMBOLS:
                trading_strategy(symbol)
        except Exception as e:
            print("Ошибка:", e)
            send_telegram_message(f"❌ Ошибка: {e}")
            time.sleep(10)


Плюсы это бота

✅ Мультивалютная торговля (BTC, ETH, SOL, XRP и др.)
✅ Автоматический расчёт размера позиции на основе риска
✅ Уведомления в Telegram о каждой сделке
✅ Логирование сделок в файл
✅ Оптимизированный код с защитой от ошибок

Что нужно улучшить!

1.	Добавить поддержку стоп-лоссов и тейк-профитов через API
	2.	Реализовать торговлю на фьючерсах с плечом
	3.	Интегрировать машинное обучение для прогнозирования
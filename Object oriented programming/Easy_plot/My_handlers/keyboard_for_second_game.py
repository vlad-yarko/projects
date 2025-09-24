from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

choose = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='1'),
            KeyboardButton(text='2'),
            KeyboardButton(text='3')
        ]
    ], one_time_keyboard=True, resize_keyboard=True
)

lan = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Англійська"),
            KeyboardButton(text="Українська")
        ]
    ], resize_keyboard=True, one_time_keyboard=True
)
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

choose = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='1', callback_data='1'),
            InlineKeyboardButton(text='2', callback_data='2'),
            InlineKeyboardButton(text='3', callback_data='3')
        ]
    ]
)
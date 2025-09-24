from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

choose3 = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='1', callback_data='1'),
            InlineKeyboardButton(text='2', callback_data='2'),
            InlineKeyboardButton(text='3', callback_data='3')
        ]
    ]
)

languages = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='English', callback_data='English')
        ],
        [
            InlineKeyboardButton(text='Russian', callback_data='Russian')
        ],
        [
            InlineKeyboardButton(text='Ukrainian', callback_data='Ukrainian')
        ]
    ]
)

choose4 = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='1', callback_data='1'),
            InlineKeyboardButton(text='2', callback_data='2')
        ],
        [
            InlineKeyboardButton(text='3', callback_data='3'),
            InlineKeyboardButton(text='4', callback_data='4')
        ]
    ]
)


choose2 = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='1', callback_data='1'),
            InlineKeyboardButton(text='2', callback_data='2')
        ]
    ]
)
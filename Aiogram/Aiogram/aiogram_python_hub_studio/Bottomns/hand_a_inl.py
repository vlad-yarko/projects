from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

choice = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='left', callback_data='left'),
            InlineKeyboardButton(text='right', callback_data='right')
        ]
    ]
)


choice1 = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='YEEEEAHHHH', callback_data='puk')
        ]
    ]
)



from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


class Button:

    def __init__(self, text, callback_data):
        self.text = text
        self.callback_data = callback_data


def inline_keyboard_new_rows(*buttons):
    keyboard = [[InlineKeyboardButton(text=button.text, callback_data=button.callback_data)] for button in buttons]

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard
    )

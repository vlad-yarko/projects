from src.telegram.bot_app.utils.base_utils import BaseKeyboard
from src.telegram.bot_app.utils.main_utils import CallbackButton


start_keyboard = BaseKeyboard(
    [
        CallbackButton(text='help', callback='help'),
        CallbackButton(text='filter', callback='filter'),
        CallbackButton(text='search', callback='search')
    ]
).keyboard()


help_keyboard = BaseKeyboard(
    [
        CallbackButton(text='advanced help', callback='advanced_help')
    ]
).keyboard()


admin_keyboard = BaseKeyboard(
    [
        CallbackButton(text='mailing', callback='mailing')
    ]
).keyboard()

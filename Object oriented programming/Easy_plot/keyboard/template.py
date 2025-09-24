from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def act(act1: str, act2: str, act3: str, text: str) -> list:
    action = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text='1. ' + act1),
                KeyboardButton(text='2. ' + act2),
                KeyboardButton(text='3. ' + act3)
            ]
        ],
        input_field_placeholder='Choose your variant',
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return [text, action]


def end_act(text):
    return text


def end_game():
    return """
Game over
Для того щоб почати заново, скористуйтесь командою /restart_game
"""
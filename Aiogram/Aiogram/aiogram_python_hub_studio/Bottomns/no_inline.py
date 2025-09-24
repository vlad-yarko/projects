from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

all_buttons = ReplyKeyboardMarkup(
        keyboard=[
            [
            KeyboardButton(text='Uncrowned king'),
            KeyboardButton(text='My name is Drago')
        ],
        [
            KeyboardButton(text='LNCLFESh')
        ]
        ], resize_keyboard=True, input_field_placeholder='Choose your side', one_time_keyboard=True
)


loc_and_phnum = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text='loc', request_location=True)
        ],
        [
            KeyboardButton(text='number', request_contact=True)
        ]
    ], resize_keyboard=True
)
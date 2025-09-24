from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from src.telegram.bot_app.utils.kb_inl_utils import inline_keyboard_new_rows, Button
from src.telegram.bot_app.utils.product_utils import brands


condition_new_button = Button(text='new', callback_data='condition_new')
condition_used_button = Button(text='used', callback_data='condition_used')
condition_all_button = Button(text='all', callback_data='condition_all')

condition_keyboard = inline_keyboard_new_rows(condition_new_button, condition_used_button, condition_all_button)


def category_brand_keyboard(to_remove, buttons):
    for button in buttons:
        if button.callback_data.endswith(to_remove) and 'okay' not in to_remove and 'all' not in to_remove:
            buttons.remove(button)
            break
    if len(buttons) <= 2:
        return False
    # buttons.append(Button(text='all', callback_data='category_all'))
    keyboard = inline_keyboard_new_rows(*buttons)
    return keyboard, buttons


brand_buttons = [Button(text=brand, callback_data=f'brand_{brand}') for brand in brands]
brand_buttons.append(Button(text='all', callback_data='brand_all'))
brand_buttons.append(Button(text='okay', callback_data='brand_okay'))
brand_keyboard = inline_keyboard_new_rows(*brand_buttons)


def url_button(product):
    button = InlineKeyboardButton(text='more', url=product[0].url)
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                button
            ]
        ]
    )

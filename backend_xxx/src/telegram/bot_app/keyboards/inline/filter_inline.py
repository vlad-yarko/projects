from src.telegram.bot_app.utils.filter_utils import (
    FilterKeyboard,
    brands
)
from src.telegram.bot_app.utils.main_utils import (
    CallbackButton,
    button_all,
    button_ok,
    sort_keyboard
)


filter_keyboard = FilterKeyboard(
    [
        CallbackButton(text='category', callback='filter_category'),
        CallbackButton(text='brand', callback='filter_brand'),
        CallbackButton(text='price', callback='filter_price'),
        CallbackButton(text='condition', callback='filter_condition'),
        CallbackButton(text='discount', callback='filter_discount'),
    ]
).keyboard()


category_button = button_all('category')
discount_button = button_all('discount')
brand_button = button_all('brand')
condition_button = button_all('condition')

condition_buttons = sorted([
    CallbackButton(text='new', callback='condition_new'),
    CallbackButton(text='used', callback='condition_used'),
    condition_button,
    button_ok('condition')
], key=sort_keyboard)
condition_keyboard = FilterKeyboard(
    condition_buttons
).keyboard()


brand_buttons = [
        CallbackButton(text=brand, callback=f'brand_{brand}') for brand in brands
]
brand_buttons.append(brand_button)
brand_buttons.append(button_ok('brand'))
brand_buttons = sorted(brand_buttons, key=sort_keyboard)
brand_keyboard = FilterKeyboard(
    brand_buttons
).keyboard()


discount_buttons = sorted([
    CallbackButton(text='yes', callback='discount_used'),
    CallbackButton(text='no', callback='discount_new'),
    discount_button,
    button_ok('discount')
], key=sort_keyboard)


category_buttons = sorted([
    CallbackButton(text='other', callback='category_1'),
    CallbackButton(text='pants', callback='category_2'),
    CallbackButton(text='coats', callback='category_3'),
    CallbackButton(text='sweaters', callback='category_4'),
    CallbackButton(text='shoes', callback='category_5'),
    CallbackButton(text='summer clothes', callback='category_6'),
    CallbackButton(text='underwear clothes', callback='category_7'),
    CallbackButton(text='bags', callback='category_8'),
    CallbackButton(text='hats', callback='category_9'),
    category_button,
    button_ok('category')
], key=sort_keyboard)

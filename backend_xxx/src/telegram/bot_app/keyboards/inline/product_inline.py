# from src.telegram.bot_app.utils.product_utils import (
#     ProductKeyboard,
#     brands
# )
# from src.telegram.bot_app.utils.main_utils import (
#     CallbackButton,
#     button_all,
#     button_ok,
#     sort_keyboard
# )
#
# category_button = button_all('category')
# discount_button = button_all('discount')
# brand_button = button_all('brand')
# condition_button = button_all('condition')
#
# condition_buttons = sorted([
#     CallbackButton(text='new', callback='condition_new'),
#     CallbackButton(text='used', callback='condition_used'),
#     condition_button
# ], key=sort_keyboard)
# condition_keyboard = ProductKeyboard(
#     condition_buttons
# ).keyboard()
#
#
# brand_buttons = [
#         CallbackButton(text=brand, callback=f'brand_{brand}') for brand in brands
# ]
# brand_buttons.append(brand_button)
# brand_buttons.append(button_ok('brand'))
# brand_buttons = sorted(brand_buttons, key=sort_keyboard)
# brand_keyboard = ProductKeyboard(
#     brand_buttons
# ).keyboard()
#
#
# filter_keyboard = ProductKeyboard(
#     [
#         CallbackButton(text='category', callback='filter_category'),
#         CallbackButton(text='brand', callback='filter_brand'),
#         CallbackButton(text='price', callback='filter_price'),
#         CallbackButton(text='condition', callback='filter_condition'),
#         CallbackButton(text='discount', callback='filter_discount')
#     ]
# ).keyboard()
#
#
# discount_buttons = sorted([
#     CallbackButton(text='used', callback='discount_used'),
#     CallbackButton(text='new', callback='discount_new'),
#     discount_button
# ], key=sort_keyboard)
#
#
# category_buttons = sorted([
#     CallbackButton(text='other', callback='category_1'),
#     CallbackButton(text='pants', callback='category_2'),
#     CallbackButton(text='coats', callback='category_3'),
#     CallbackButton(text='sweaters', callback='category_4'),
#     CallbackButton(text='shoes', callback='category_5'),
#     CallbackButton(text='summer clothes', callback='category_6'),
#     CallbackButton(text='underwear clothes', callback='category_7'),
#     CallbackButton(text='bags', callback='category_8'),
#     CallbackButton(text='hats', callback='category_9'),
#     category_button,
#     button_ok('category')
# ], key=sort_keyboard)
#
#
# all_buttons = {
#     'category': category_buttons,
#     'condition': condition_buttons,
#     'discount': discount_buttons,
#     'brand': list(CallbackButton(text=brand, callback=f'brand_{brand}') for brand in brands)
# }
#
#
# start_keyboard = ProductKeyboard(
#     [
#         CallbackButton(text='help', callback='help'),
#         CallbackButton(text='products', callback='products'),
#         CallbackButton(text='search', callback='search')
#     ]
# ).keyboard()

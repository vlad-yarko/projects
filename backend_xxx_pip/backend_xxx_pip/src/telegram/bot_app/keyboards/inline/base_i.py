from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.utils.kb_inl_utils import inline_keyboard_new_rows, Button
from src.telegram.bot_app.databases.requests import orm_all_categories


start_help_button = Button(text='help', callback_data='help')
start_products_button = Button(text='products', callback_data='products')
start_search_button = Button(text='search', callback_data='search')

start_keyboard = inline_keyboard_new_rows(start_help_button, start_products_button, start_search_button)


help_button = Button(text='products help', callback_data='products-help')

help_keyboard = inline_keyboard_new_rows(help_button)


mailing_button = Button(text='mailing', callback_data='mailing')

admin_keyboard = inline_keyboard_new_rows(mailing_button)


async def category_keyboard(session: AsyncSession):
    buttons = [Button(text=category.name, callback_data='category_' + str(category.id)) for category in
               await orm_all_categories(session)]
    buttons.append(Button(text='all', callback_data='category_all'))
    buttons.append(Button(text='okay', callback_data='category_okay'))
    keyboard = inline_keyboard_new_rows(*buttons)
    return keyboard, buttons

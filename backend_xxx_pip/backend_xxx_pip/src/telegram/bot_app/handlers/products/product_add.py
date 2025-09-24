from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.fsm.base_f import ProductState
from src.telegram.bot_app.keyboards.inline.product_i import condition_keyboard, category_brand_keyboard, brand_keyboard, brand_buttons, url_button
from src.telegram.bot_app.messages.base_mesages import products
from src.telegram.bot_app.middlewares.base_m import CreateConnDB
from src.telegram.bot_app.filters.base_f import CallDataStarts
from src.telegram.bot_app.utils.base_u import split_data
from src.telegram.bot_app.messages.product_m import condition_m, brand_m, result
from src.telegram.bot_app.databases.models import MyProduct
from src.telegram.bot_app.databases.requests import orm_get_products


async def category_hand_add(callback, state):
    data = await state.get_data()
    category = data['category'] + split_data(callback.data)
    buttons = data['categories']
    keyboard_data = category_brand_keyboard(callback.data.split('_')[1], buttons)
    if not callback.data.endswith('okay') or not callback.data.endswith('all'):
        await state.update_data(category=category)
    if 'all' in category or not keyboard_data or callback.data.endswith('okay'):
        await callback.message.answer(
            text=condition_m(),
            reply_markup=condition_keyboard
        )
        await callback.answer('Click')
        await state.set_state(ProductState.condition)
    else:
        await state.update_data(categories=keyboard_data[1])
        await callback.message.answer(
            text=products(),
            reply_markup=keyboard_data[0]
        )
    await callback.answer('Click')


async def condition_hand_add(callback, state):
    data = await state.get_data()
    condition = data['condition']
    await state.update_data(condition=condition + split_data(callback.data), brands=brand_buttons)
    await state.set_state(ProductState.brand)
    await callback.message.answer(
        text=brand_m(),
        reply_markup=brand_keyboard
    )
    await callback.answer('Click')


async def brand_hand_add(callback, state, session):
    data = await state.get_data()
    brand = data['brand'] + split_data(callback.data)
    brands = data['brands']
    current_brand = callback.data.split('_')[1]
    await callback.answer('Click')
    keyboard_data = category_brand_keyboard(current_brand, brands)
    if not callback.data.endswith('okay') or not callback.data.endswith('all'):
        await state.update_data(brand=brand, brands=brands)
    if 'all' in brand or not keyboard_data or callback.data.endswith('okay'):
        items = await get_all_products(state, session)
        if items:
            for product in items:
                await callback.message.answer(
                    text=result(product),
                    reply_markup=url_button(product)
                )
        else:
            await callback.message.answer('No such product')
    else:
        await state.update_data(brands=keyboard_data[1])
        await callback.message.answer(
            text=brand_m(),
            reply_markup=keyboard_data[0]
        )


async def get_all_products(state: FSMContext, session: AsyncSession):
    smtp = list()
    data = await state.get_data()
    category = data['category']
    condition = data['condition']
    brand = data['brand']
    if 'all' not in category and category:
        smtp.append(MyProduct.category_id.in_(map(int, filter(lambda x: x.isdigit(), category.strip('_').split('_')))))
    if 'all' not in brand and brand:
        smtp.append(MyProduct.brand.in_(brand.split('_')))
    if 'all' not in condition and condition:
        smtp.append(MyProduct.condition == condition)
    items = await orm_get_products(smtp, session)
    return items

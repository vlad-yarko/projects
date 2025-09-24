from aiogram import Router
from aiogram.filters import StateFilter
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.fsm.base_f import ProductState
from src.telegram.bot_app.keyboards.inline.product_i import condition_keyboard, category_brand_keyboard, brand_keyboard, brand_buttons
from src.telegram.bot_app.messages.base_mesages import products
from src.telegram.bot_app.middlewares.base_m import CreateConnDB
from src.telegram.bot_app.filters.base_f import CallDataStarts
from src.telegram.bot_app.utils.base_u import split_data
from src.telegram.bot_app.messages.product_m import condition_m, brand_m

from src.telegram.bot_app.handlers.products.product_add import category_hand_add, condition_hand_add, brand_hand_add


product_router = Router()
product_router.message.filter(StateFilter(ProductState))
product_router.callback_query.filter(StateFilter(ProductState))
product_router.callback_query.middleware(CreateConnDB())
product_router.message.middleware(CreateConnDB())


@product_router.callback_query(StateFilter(ProductState.category), CallDataStarts('category_'))
async def category_hand(callback: CallbackQuery, state: FSMContext):
    await category_hand_add(callback, state)


@product_router.callback_query(StateFilter(ProductState.condition), CallDataStarts('condition_'))
async def condition_hand(callback: CallbackQuery, state: FSMContext):
    await condition_hand_add(callback, state)


@product_router.callback_query(StateFilter(ProductState.brand), CallDataStarts('brand_'))
async def brand_hand(callback: CallbackQuery, state: FSMContext, session: AsyncSession):
    await brand_hand_add(callback, state, session)



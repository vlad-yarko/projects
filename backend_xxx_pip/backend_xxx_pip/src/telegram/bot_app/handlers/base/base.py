from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.messages.base_mesages import start, help_m, products, help_products, search_m, admin_panel_m
from src.telegram.bot_app.keyboards.inline.base_i import start_keyboard, help_keyboard, admin_keyboard, category_keyboard
from src.telegram.bot_app.filters.base_f import CallDataEq
from src.telegram.bot_app.fsm.base_f import SearchState, ProductState, AdminState
from src.telegram.bot_app.handlers.base.base_add import register_user
from src.telegram.bot_app.middlewares.base_m import CreateConnDB, IsAdmin


base_router = Router()
base_router.message.filter(StateFilter(None))
base_router.callback_query.filter(StateFilter(None))
base_router.message.middleware(CreateConnDB())
base_router.callback_query.middleware(CreateConnDB())

base_router2 = Router()
base_router.message.filter(StateFilter('*'))

special_router = Router()
special_router.message.middleware(IsAdmin())
special_router.message.filter(StateFilter(None))


@base_router.message(Command('start'))
async def start_hand(message: Message, session: AsyncSession):
    await register_user(session, message.from_user.id)
    await message.answer(
        text=start(message.from_user.username),
        reply_markup=start_keyboard
    )


@base_router.message(Command('help'))
async def help_hand_m(message: Message):
    await message.answer(
        text=help_m(),
        reply_markup=help_keyboard
    )


@base_router.callback_query(CallDataEq('help'))
async def help_hand_c(callback: CallbackQuery):
    await callback.message.answer(
        text=help_m(),
        reply_markup=help_keyboard
    )
    return callback.answer('Click')


@base_router.message(Command('products'))
async def products_hand_m(message: Message, state: FSMContext, session: AsyncSession):
    await state.set_state(ProductState.category)
    keyboard, buttons = await category_keyboard(session)
    await state.set_state(ProductState.category)
    await state.update_data(
        category='',
        brand='',
        price='',
        condition='',
        categories=buttons
    )
    await message.answer(
        text=products(),
        reply_markup=keyboard
    )


@base_router.callback_query(CallDataEq('products'))
async def products_hand_m(callback: CallbackQuery, state: FSMContext, session: AsyncSession):
    await callback.answer('Click')
    await state.set_state(ProductState.category)
    keyboard, buttons = await category_keyboard(session)
    await state.update_data(
        category='',
        brand='',
        price='',
        condition='',
        categories=buttons,
    )
    await callback.message.answer(
        text=products(),
        reply_markup=keyboard
    )


@base_router.callback_query(CallDataEq('products-help'))
async def products_help_hand_c(callback: CallbackQuery):
    await callback.message.answer(
        text=help_products()
    )
    await callback.answer('Click')


@base_router.message(Command('search'))
async def start_search_hand(message: Message, state: FSMContext):
    await state.set_state(SearchState.active)
    await message.answer(
        text=search_m()
    )


@base_router.callback_query(CallDataEq('search'))
async def start_search_hand(callback: CallbackQuery, state: FSMContext):
    await state.set_state(SearchState.active)
    await callback.message.answer(
        text=search_m()
    )
    await callback.answer('Click')


@base_router2.message(Command('quit'))
async def quit_hand(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is not None:
        await state.clear()
        await message.answer('quit')
        return
    await message.asnwer('You are in menu')


@special_router.message(Command('admin'))
async def admin_start_hand(message: Message, state: FSMContext):
    await state.set_state(AdminState.active)
    await message.answer(
        text=admin_panel_m(message.from_user.username),
        reply_markup=admin_keyboard
    )

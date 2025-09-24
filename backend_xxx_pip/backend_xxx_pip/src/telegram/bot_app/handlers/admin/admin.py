from aiogram import Router
from aiogram.filters import StateFilter
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

from src.telegram.bot_app.fsm.base_f import AdminState
from src.telegram.bot_app.middlewares.base_m import IsAdmin
from src.telegram.bot_app.filters.base_f import CallDataEq
from src.telegram.bot_app.messages.admin_messages import mailing_m
from src.telegram.bot_app.keyboards.inline.admin_i import mailing_keyboard


admin_router = Router()
admin_router.message.filter(StateFilter(AdminState))
admin_router.callback_query.filter(StateFilter(AdminState))
admin_router.message.middleware(IsAdmin())
admin_router.callback_query.middleware(IsAdmin())


@admin_router.callback_query(CallDataEq('mailing'))
async def f(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer(
        text=mailing_m(),
        reply_markup=mailing_keyboard
    )
    await state.set_state(AdminState.mailing)
    await callback.answer('Click')


@admin_router.callback_query(CallDataEq('mailing_text'))
async def mailing_text_hand(callback: CallbackQuery):
    pass


@admin_router.callback_query(CallDataEq('mailing_photo'))
async def mailing_photo_hand(callback: CallbackQuery):
    pass


@admin_router.callback_query(CallDataEq('mailing_media'))
async def mailing_media_hand(callback: CallbackQuery):
    pass

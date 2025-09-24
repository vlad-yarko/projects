from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.utils.base_utils import BaseCallbackResponse, BaseMessageResponse
from src.telegram.bot_app.messages.base_text import *
from src.telegram.bot_app.keyboards.inline.filter_inline import filter_keyboard
from src.telegram.bot_app.keyboards.inline.base_inline import start_keyboard, help_keyboard
from src.telegram.bot_app.filters.main_filter import CallDataEq
from src.telegram.bot_app.middlewares.main_middlewares import CreateConnDB


router = Router()
router.message.filter(StateFilter(None))
router.callback_query.filter(StateFilter(None))
router.message.middleware(CreateConnDB())
router.callback_query.middleware(CreateConnDB())


@router.message(Command('start'))
async def start_hand(message: Message, session: AsyncSession):
    await BaseMessageResponse(
        message=message,
        text=start_hand_text.render(username=message.from_user.username),
        keyboard=start_keyboard
    ).start_hand_response(session)


@router.message(Command('help'))
async def help_hand_m(message: Message):
    await BaseMessageResponse(
        message=message,
        text=help_hand_text.render(),
        keyboard=help_keyboard
    ).response()


@router.callback_query(CallDataEq('help'))
async def help_hand_c(callback: CallbackQuery):
    await BaseCallbackResponse(
        callback=callback,
        text=help_hand_text.render(),
        keyboard=help_keyboard,
        click_text='Click'
    ).response()


@router.message(Command('filter'))
async def start_filter_hand_m(message: Message, state: FSMContext):
    await BaseMessageResponse(
        message=message,
        text=start_filter_hand_text.render(),
        keyboard=filter_keyboard,
        state=state
    ).start_filter_hand_response()


@router.callback_query(CallDataEq('filter'))
async def start_filter_hand_c(callback: CallbackQuery, state: FSMContext):
    await BaseCallbackResponse(
        callback=callback,
        text=start_filter_hand_text.render(),
        keyboard=filter_keyboard,
        state=state
    ).start_filter_hand_response()


@router.callback_query(CallDataEq('advanced_help'))
async def advanced_help_hand(callback: CallbackQuery):
    await BaseCallbackResponse(
        callback=callback,
        text=advanced_help_hand_text.render()
    ).response()


@router.message(Command('search'))
async def start_search_hand(message: Message, state: FSMContext):
    await BaseMessageResponse(
        message=message,
        text=start_search_hand_text.render(),
        state=state
    ).start_search_hand_response()


@router.callback_query(CallDataEq('search'))
async def start_search_hand(callback: CallbackQuery, state: FSMContext):
    await BaseCallbackResponse(
        callback=callback,
        text=start_search_hand_text.render(),
        state=state,
        click_text='Click'
    ).start_search_hand_response()

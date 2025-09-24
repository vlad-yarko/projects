from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import StateFilter, Command
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.utils.filter_utils import (
    FilterCallbackResponse,
    FilterMessageResponse,
    okay_states,
    add_remove_states
)
from src.telegram.bot_app.messages.filter_text import *
from src.telegram.bot_app.keyboards.inline.filter_inline import filter_keyboard
from src.telegram.bot_app.filters.main_filter import CallDataStarts, CallDataEq, StateIn, InCallData
from src.telegram.bot_app.fsm.main_fsm import FilterState
from src.telegram.bot_app.middlewares.main_middlewares import CreateConnDB


router = Router()
router.message.filter(StateFilter(FilterState))
router.callback_query.filter(StateFilter(FilterState))
router.callback_query.middleware(CreateConnDB())
router.message.middleware(CreateConnDB())


@router.callback_query(CallDataEq('filter_price'), StateFilter(FilterState.active))
async def filter_price_hand(callback: CallbackQuery, state: FSMContext):
    pass


@router.callback_query(InCallData('okay'), StateIn(okay_states))
async def filter_okay_hand(callback: CallbackQuery, state: FSMContext):
    await FilterCallbackResponse(
        callback=callback,
        text=filter_okay_hand_text.render(),
        state=state,
        keyboard=filter_keyboard
    ).filter_okay_hand_response()


@router.callback_query(InCallData('all'), StateIn(add_remove_states))
async def filter_all_hand(callback: CallbackQuery, state: FSMContext):
    await FilterCallbackResponse(
        callback=callback,
        text=universal_hand_text.render(),
        state=state,
        click_text='Click'
    ).filter_all_hand_response()


@router.callback_query(CallDataStarts('filter_'), StateFilter(FilterState.active))
async def universal_hand(callback: CallbackQuery, state: FSMContext):
    await FilterCallbackResponse(
        callback=callback,
        text=universal_hand_text.render(),
        state=state,
        click_text='CLick'
    ).universal_hand_response()


@router.callback_query(InCallData('add'), StateIn(add_remove_states))
async def add_filter_hand(callback: CallbackQuery, state: FSMContext):
    await FilterCallbackResponse(
        callback=callback,
        text=add_filter_hand_text.render(),
        state=state,
        click_text='Click'
    ).add_filter_hand_response()


@router.callback_query(InCallData('remove'), StateIn(add_remove_states))
async def remove_filter_hand(callback: CallbackQuery, state: FSMContext):
    await FilterCallbackResponse(
        callback=callback,
        text=remove_filter_hand_text.render(),
        state=state,
        click_text='Click'
    ).remove_filter_hand_response()


@router.message(Command('search'), StateFilter(FilterState.active))
async def search_hand(message: Message):
    pass

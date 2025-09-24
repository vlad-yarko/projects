from aiogram import Router, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
import Easy_plot.My_handlers.actions_for_second_game as act
from aiogram.types import ReplyKeyboardRemove
from Easy_plot.keyboard.inline_keyboard import choose
from Easy_plot.My_filters.all_filters import DataEq
import Easy_plot.My_handlers.end_for_second_game as end_act

inline_game_router = Router()


class Actions(StatesGroup):
    act1 = State()
    act2 = State()
    act3 = State()


@inline_game_router.message(Command("restart_game"))
@inline_game_router.message(Command('Inline_second_game'))
async def start_game(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("""
/restart_game - continue game from the beginning
/quit_game - return to main menu
""", reply_markup=ReplyKeyboardRemove())
    await message.answer(act.act1, reply_markup=choose)
    await state.set_state(Actions.act1)


@inline_game_router.callback_query(StateFilter('*'), Command('quit'))
async def quit_game(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("/Щоб розпочати гру, використай команду /start_game")


@inline_game_router.callback_query(StateFilter(Actions.act1), DataEq('1'))
async def act1_1(callback: CallbackQuery, state: FSMContext):
    await state.update_data(act1=callback.data)
    await callback.message.answer(act.act2, reply_markup=choose)
    await state.set_state(Actions.act2)
    await callback.answer('YEEEP')


@inline_game_router.callback_query(StateFilter(Actions.act1), DataEq('2'))
async def act1_2(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer(end_act.act1_end2)
    await callback.message.answer(act.end)
    await callback.answer('NOOOOO')


@inline_game_router.callback_query(StateFilter(Actions.act1), DataEq('3'))
async def act1_3(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer(end_act.act1_end3)
    await callback.message.answer(act.end)
    await callback.answer()


@inline_game_router.callback_query(StateFilter(Actions.act2), DataEq('1'))
async def act2_1(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer(end_act.act2_end1)
    await callback.message.answer(act.end)


@inline_game_router.callback_query(StateFilter(Actions.act2), DataEq('2'))
async def act2_1(callback: CallbackQuery, state: FSMContext):
    await state.update_data(act2=callback.data)
    await callback.message.answer(act.act3, reply_markup=choose)
    await state.set_state(Actions.act3)


@inline_game_router.callback_query(StateFilter(Actions.act2), DataEq('3'))
async def act2_3(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer(end_act.act2_end3)
    await callback.message.answer(act.end)
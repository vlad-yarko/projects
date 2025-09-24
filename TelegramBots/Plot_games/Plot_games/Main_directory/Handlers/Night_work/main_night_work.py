from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import StateFilter, Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from Main_directory.Filters.all_filters import LanEq, States, CallEq
import act_night_rus as act_rus
import act_night_ukr as act_ukr
import act_night_eng as act_eng
from Main_directory.Keyboard.inline_keyboard import choose2, choose3, choose4


class ActionsNight(StatesGroup):
    act1 = State()
    act2 = State()
    act3 = State()
    act4 = State()
    act5 = State()
    all_actions = ["ActionsNight:act1", "ActionsNight:act2", "ActionsNight:act3", "ActionsNight:act4", "ActionsNight:act5"]


night_work_router_ukr = Router()
night_work_router_eng = Router()
night_work_router_rus = Router()

night_work_router_ukr.message.filter(LanEq('Ukrainian'), States(ActionsNight))
night_work_router_eng.message.filter(LanEq('English'), States(ActionsNight))
night_work_router_rus.message.filter(LanEq('Russian'), States(ActionsNight))

night_work_routers = [night_work_router_eng, night_work_router_rus, night_work_router_ukr]


@night_work_router_ukr.message(Command('Night_work'))
@night_work_router_eng.message(Command('Night_work'))
@night_work_router_rus.message(Command('Night_work'))
async def start_game(message: Message, state: FSMContext):
    await message.answer("""
You started the game 'Night work'
To quit the game use /quit
To restart the game use /restart
""")
    if LanEq("English"):
        await message.answer(act_eng.act1, reply_markup=choose4)
    elif LanEq("Ukrainian"):
        await message.answer(act_ukr.act1, reply_markup=choose4)
    elif LanEq("Russian"):
        await message.answer(act_rus.act1, reply_markup=choose4)
    await state.set_state(ActionsNight.act1)


@night_work_router_ukr.message(Command('restart'))
@night_work_router_eng.message(Command('restart'))
@night_work_router_rus.message(Command('restart'))
async def restart_game(message: Message, state: FSMContext):
    await message.answer("You restarted the game 'Night work'")
    if LanEq("English"):
        await message.answer(act_eng.act1, reply_markup=choose4)
    elif LanEq("Ukrainian"):
        await message.answer(act_ukr.act1, reply_markup=choose4)
    elif LanEq("Russian"):
        await message.answer(act_rus.act1, reply_markup=choose4)
    await state.set_state(ActionsNight.act1)


@night_work_router_ukr.message(Command('quit'))
@night_work_router_eng.message(Command('quit'))
@night_work_router_rus.message(Command('quit'))
async def quit_game(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("You quit the game 'Night work'")


@night_work_router_rus.callback_query(CallEq('1'), StateFilter(ActionsNight.act1))
async def act1_1(callback: CallbackQuery, state: FSMContext):
    await state.update_data(act1='1')
    await callback.message.answer(act_rus)
    await callback.answer('1')


@night_work_router_rus.callback_query(CallEq('2'), StateFilter(ActionsNight.act1))
async def act1_2(callback: CallbackQuery, state: FSMContext):
    await state.update_data(act1='2')
    await callback.message.answer(act_rus)
    await callback.message.answer(act_rus.end)
    await callback.answer('2')


@night_work_router_rus.callback_query(CallEq('3'), StateFilter(ActionsNight.act1))
async def act1_3(callback: CallbackQuery, state: FSMContext):
    await state.update_data(act1='3')
    await callback.message.answer(act_rus)
    await callback.message.answer(act_rus.end)
    await callback.answer('3')


@night_work_router_rus.callback_query(CallEq('4'), StateFilter(ActionsNight.act1))
async def act1_1(callback: CallbackQuery, state: FSMContext):
    await state.update_data(act1='4')
    await callback.message.answer(act_rus)
    await callback.answer('4')

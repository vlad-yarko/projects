from aiogram import Router, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
import Easy_plot.My_handlers.actions_for_second_game as act
from aiogram.types import ReplyKeyboardRemove
from Easy_plot.My_handlers.keyboard_for_second_game import choose
from Easy_plot.My_filters.all_filters import MessEq, Language, DefaultLanguage
import Easy_plot.My_handlers.end_for_second_game as end_act
import Easy_plot.My_handlers.actions_for_second_game_english as act_eng
import Easy_plot.My_handlers.end_act_english as end_eng

second_game_router = Router()
second_game_router_eng = Router()

second_game_router.message.filter(DefaultLanguage('українська'))
second_game_router_eng.message.filter(Language('англійська'))


class Actions(StatesGroup):
    act1 = State()
    act2 = State()
    act3 = State()


@second_game_router.message(Command("restart_game"))
@second_game_router.message(Command('Second_game'))
async def start_game(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("""
/restart_game - continue game from the beginning
/quit_game - return to main menu
""", reply_markup=ReplyKeyboardRemove())
    await message.answer(act.act1, reply_markup=choose)
    await state.set_state(Actions.act1)


@second_game_router.message(StateFilter('*'), Command('quit'))
async def quit_game(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("/Щоб розпочати гру, використай команду /start_game")


@second_game_router.message(StateFilter(Actions.act1), MessEq('1'))
async def act1_1(message: Message, state: FSMContext):
    await state.update_data(act1=message.text)
    await message.answer(act.act2, reply_markup=choose)
    await state.set_state(Actions.act2)


@second_game_router.message(StateFilter(Actions.act1), MessEq('2'))
async def act1_2(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_act.act1_end2)
    await message.answer(act.end)


@second_game_router.message(StateFilter(Actions.act1), MessEq('3'))
async def act1_3(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_act.act1_end3)
    await message.answer(act.end)


@second_game_router.message(StateFilter(Actions.act2), MessEq('1'))
async def act2_1(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_act.act2_end1)
    await message.answer(act.end)


@second_game_router.message(StateFilter(Actions.act2), MessEq('2'))
async def act2_1(message: Message, state: FSMContext):
    await state.update_data(act2=message.text)
    await message.answer(act.act3, reply_markup=choose)
    await state.set_state(Actions.act3)


@second_game_router.message(StateFilter(Actions.act2), MessEq('3'))
async def act2_3(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_act.act2_end3)
    await message.answer(act.end)




#ENGLISH




@second_game_router_eng.message(Command("restart_game"))
@second_game_router_eng.message(Command('Second_game'))
async def start_game(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("""
/restart_game - continue game from the beginning
/quit_game - return to main menu
""", reply_markup=ReplyKeyboardRemove())
    await message.answer(act_eng.act1, reply_markup=choose)
    await state.set_state(ActionsEng.act1)


@second_game_router_eng.message(StateFilter('*'), Command('quit'))
async def quit_game(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("To start the game, use /start_game")


class ActionsEng(StatesGroup):
    act1 = State()
    act2 = State()
    act3 = State()


@second_game_router_eng.message(StateFilter(ActionsEng.act1), MessEq('1'))
async def act1_1(message: Message, state: FSMContext):
    await state.update_data(act1=message.text)
    await message.answer(act_eng.act2, reply_markup=choose)
    await state.set_state(ActionsEng.act2)


@second_game_router_eng.message(StateFilter(ActionsEng.act1), MessEq('2'))
async def act1_2(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_eng.act1_end2)
    await message.answer(act_eng.end)


@second_game_router_eng.message(StateFilter(ActionsEng.act1), MessEq('3'))
async def act1_3(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_eng.act1_end3)
    await message.answer(act_eng.end)


@second_game_router_eng.message(StateFilter(ActionsEng.act2), MessEq('1'))
async def act2_1(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_eng.act2_end1)
    await message.answer(act_eng.end)


@second_game_router_eng.message(StateFilter(ActionsEng.act2), MessEq('2'))
async def act2_1(message: Message, state: FSMContext):
    await state.update_data(act2=message.text)
    await message.answer(act_eng.act3, reply_markup=choose)
    await state.set_state(ActionsEng.act3)


@second_game_router_eng.message(StateFilter(ActionsEng.act2), MessEq('3'))
async def act2_3(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(end_eng.act2_end3)
    await message.answer(act_eng.end)


# @second_game_router.message(StateFilter("*"))
# @second_game_router_eng.message(StateFilter("*"))
# @second_game_router.edited_message(StateFilter("*"))
# @second_game_router_eng.edited_message(StateFilter("*"))
# async def other(message: Message):
#     await message.reply('Trash')
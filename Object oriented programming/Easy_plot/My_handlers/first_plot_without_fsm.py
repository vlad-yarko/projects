from aiogram import Router
from aiogram.types import Message
from Easy_plot.keyboard.all_keyboards import all_actions
from Easy_plot.My_filters.all_filters import MessEq
from Easy_plot.keyboard.template import end_game
from aiogram.types import ReplyKeyboardRemove
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

first_game_router = Router()


@first_game_router.message(Command('restart_game'))
@first_game_router.message(Command('First_game'))
async def start(message: Message):
    await message.answer(all_actions[1][0])
    await message.answer('Твої дії:', reply_markup=all_actions[1][1])


@first_game_router.message(MessEq('1. Сховатися під ліжком'))
async def act2(message: Message):
    await message.answer(all_actions[2][0])
    await message.answer('Твої дії:', reply_markup=all_actions[2][1])


@first_game_router.message(MessEq('2. Сховатися в шафі'))
async def act3(message: Message):
    await message.answer(all_actions[3])
    await message.answer(end_game(), reply_markup=ReplyKeyboardRemove())


@first_game_router.message(MessEq('3. Залишитися на місці'))
async def act4(message: Message):
    await message.answer(all_actions[4])
    await message.answer(end_game(), reply_markup=ReplyKeyboardRemove())


@first_game_router.message(MessEq('1. Залишитися під ліжком'))
async def act5(message: Message):
    await message.answer(all_actions[5])
    await message.answer(end_game(), reply_markup=ReplyKeyboardRemove())


@first_game_router.message(MessEq('2. Спробувати атакувати з рушницею'))
async def act6(message: Message):
    await message.answer(all_actions[6][0])
    await message.answer('Твої дії:', reply_markup=all_actions[6][1])


@first_game_router.message(MessEq('3. Спробувати домовитися'))
async def act7(message: Message):
    await message.answer(all_actions[7])
    await message.answer(end_game(), reply_markup=ReplyKeyboardRemove())

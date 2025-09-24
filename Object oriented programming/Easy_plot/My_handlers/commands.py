from aiogram import Router, Bot, F
from aiogram.types import Message
from aiogram.filters import Command, or_f, StateFilter
from Easy_plot.My_handlers.keyboard_for_second_game import lan
from Easy_plot.My_filters.all_filters import MessEq
from Easy_plot.requirenments import L

command_router = Router()
command_router.message.filter(StateFilter(None))

plots = [
    "First game",
    "Second game fsm",
    "Second game fsm and inline"
]


@command_router.message(Command('start'), StateFilter(None))
async def start_b(message: Message):
    await message.reply(f"""
Привіт {message.from_user.username}!
/Щоб розпочати гру, використай команду /start_game
""")


@command_router.message(Command('start_game'))
async def start_game(message: Message):
    await message.answer("""
Для того щоб розпочати гру, вибери собі гру через команду /choose_game
Інформацію про всі ігри ти можеш побачити через /all_plots
""")


@command_router.message(Command('all_plots'))
async def all_plots(message: Message):
    await message.answer(f"""
{plots[0]} just first game of the bot
{plots[1]} is the game with using fsm
{plots[2]} is super game
""")


@command_router.message(Command('choose_game'))
async def choose_game(message: Message):
    await message.answer("""
/First_game 
/Second_game
/Inline_second_game
""")


@command_router.message(Command('choose_language'))
async def choose_language(message: Message):
    await message.answer("Choose language for your game", reply_markup=lan)


@command_router.message(or_f(MessEq('українська'), MessEq('англійська')))
async def l(message: Message):
    L.Language = message.text
    await message.answer(f'You choosed for {L.Language} the games')


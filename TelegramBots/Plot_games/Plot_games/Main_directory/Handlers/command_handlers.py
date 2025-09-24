from aiogram import Router
from aiogram.filters import Command, StateFilter
from aiogram.types import Message, CallbackQuery
from Main_directory.constants import ALL_GAMES
from Main_directory.Keyboard.inline_keyboard import languages
from Main_directory.Filters.all_filters import CallEqM

command_router = Router()
command_router.message.filter(StateFilter(None))

languages_users = {}


@command_router.message(Command('start'))
async def start(message: Message):
    languages_users[message.from_user.id] = languages_users.get(message.from_user.id, "English")
    await message.answer(f"""
Hello {message.from_user.username}, I'm glad to see you!
You can play a lot of games with me!
For further information use /start_game
""")


@command_router.message(Command('start_game'))
async def start_game(message: Message):
    await message.answer(f"""
So, to see games that i have use /all_games
To choose language use /language, default is english
And to start you need to choose it using /choose_game
""")


@command_router.message(Command('all_games'))
async def all_games(message: Message):
    await message.answer(f"""
We have {len(ALL_GAMES)} games:
{ALL_GAMES[0]}
{ALL_GAMES[1]}
{ALL_GAMES[2]}
""")
    await message.answer(f"""
{ALL_GAMES[0]} is about boy that work in big city in night, where recently were a lot of crimes
{ALL_GAMES[1]} is about
{ALL_GAMES[2]} is about
""")


@command_router.message(Command('language'))
async def lan(message: Message):
    await message.answer("We have these languages for games:", reply_markup=languages)


@command_router.message(Command('choose_game'))
async def choose_game(message: Message):
    await message.answer(f"""
/{ALL_GAMES[0]}
/{ALL_GAMES[1]}
/{ALL_GAMES[2]}
""")


@command_router.callback_query(CallEqM('English', 'Russian', 'Ukrainian'))
async def all_languages(callback: CallbackQuery):
    languages_users[callback.from_user.id] = callback.data
    await callback.message.answer(f"You choosed {languages_users[callback.from_user.id]} for the games")
    await callback.answer(languages_users[callback.from_user.id])
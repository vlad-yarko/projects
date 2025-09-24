from config import TOKEN
from asyncio import run
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from random import choice

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(f'Hello lil bro {message.from_user.last_name}!')


@dp.message()
async def random_number(message: Message):
    await message.answer(choice(('Орел', 'Решка')))


async def main():
    await dp.start_polling(bot)


run(main())

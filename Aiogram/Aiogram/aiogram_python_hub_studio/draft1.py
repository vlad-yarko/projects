from dotenv import load_dotenv, find_dotenv
import os
from asyncio import run
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from random import choice

load_dotenv(find_dotenv())

bot = Bot(token=os.getenv('TOKEN'))
dp = Dispatcher()

ALLOWED_UPDATES = ['message']


@dp.message(CommandStart())
async def start(message: Message):
    await message.reply(f'Hello lil bro {message.from_user.full_name}!')


@dp.message()
async def random_number(message: Message):
    await bot.send_message(message.from_user.id, choice(('Uncrowned King', 'My name is Drago')))


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot, allowed_updates=ALLOWED_UPDATES)


run(main())
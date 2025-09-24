from aiogram import Bot, Dispatcher
from asyncio import run
from aiogram.types import Message


bot = Bot('7564286865:AAEJe9w7PbSghrwWJ0da8ULOByaRFJfqzSI')
dp = Dispatcher()


@dp.channel_post()
async def post(message):
    await message.answer(message.text)


@dp.message()
async def mes(message):
    await message.answer(message.text)










































async def main():
    await dp.start_polling(bot)


run(main())
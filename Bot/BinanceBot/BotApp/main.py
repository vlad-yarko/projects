import asyncio

from aiogram import Bot, Dispatcher

from config import TOKEN
from commands import commands
from routers import (
    base
)

bot = Bot(token=TOKEN)
dp = Dispatcher()
dp.include_routers(
    base.router
)


async def main():
    await bot.set_my_commands(commands=commands)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

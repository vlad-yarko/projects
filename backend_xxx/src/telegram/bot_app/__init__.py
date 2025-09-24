from aiogram import Bot, Dispatcher

from src.telegram.config import TOKEN
from src.telegram.bot_app.commands import commands
from src.telegram.bot_app.routers import (
    base,
    search,
    # product,
    filter,
    admin,
    special
)


bot = Bot(
    token=TOKEN
)

dp = Dispatcher()

dp.include_routers(
    special.router,
    base.router,
    # product.router,
    filter.router,
    search.router,
    # admin.router
)


async def start_bot_app():
    await bot.set_my_commands(commands=commands)
    await dp.start_polling(bot)

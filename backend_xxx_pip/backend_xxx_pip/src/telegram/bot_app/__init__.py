from aiogram import Bot, Dispatcher

from src.telegram.config import TOKEN
from src.telegram.bot_app.cmds import commands
from src.telegram.bot_app.handlers.base.base import base_router, base_router2, special_router
from src.telegram.bot_app.handlers.search.search import search_router
from src.telegram.bot_app.handlers.products.product import product_router
from src.telegram.bot_app.handlers.admin.admin import admin_router


bot = Bot(
    token=TOKEN
)

dp = Dispatcher()

dp.include_routers(
    base_router,
    base_router2,
    special_router,
    search_router,
    product_router,
    admin_router
)


async def start_bot_app():
    await bot.set_my_commands(commands=commands)
    await dp.start_polling(bot)

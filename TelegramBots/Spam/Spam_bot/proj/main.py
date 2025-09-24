from aiogram import Bot, Dispatcher
from dotenv import load_dotenv, find_dotenv
import os
from asyncio import run


load_dotenv(find_dotenv())

from proj.Databases.engine import db_engine

bot = Bot(token=os.getenv('TOKEN'))
dp = Dispatcher()


from proj.Handlers.cmd_h import command_router
from proj.Handlers.admin import admin_router
dp.include_routers(command_router, admin_router)
# from proj.Handlers.test import test_router
# dp.include_routers(test_router)


async def main():
    await db_engine()
    await dp.start_polling(bot)


run(main())
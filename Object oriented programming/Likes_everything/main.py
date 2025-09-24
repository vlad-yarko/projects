from asyncio import run
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv, find_dotenv
import os
from Commands_bot.all_commands import cmds, all_updates
from Handlers.all_handlers import router

load_dotenv(find_dotenv())

bot = Bot(token=os.getenv('TOKEN'))
dp = Dispatcher()
dp.include_router(router)


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=cmds)
    await dp.start_polling(bot, allowed_updates=all_updates)


run(main())
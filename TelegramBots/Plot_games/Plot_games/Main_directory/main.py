from dotenv import find_dotenv, load_dotenv
import os
from aiogram import Bot, Dispatcher
from asyncio import run
from Commands.all_commands import bot_commands
from Handlers.command_handlers import command_router
from Handlers.Night_work.main_night_work import night_work_routers

load_dotenv(find_dotenv())

bot = Bot(token=os.getenv('TOKEN'))
dp = Dispatcher()

dp.include_routers(
    command_router,
    *night_work_routers,

)


async def main():
    await bot.set_my_commands(commands=bot_commands)
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


run(main())
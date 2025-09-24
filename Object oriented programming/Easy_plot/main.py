from aiogram import Bot, Dispatcher
from asyncio import run
from dotenv import load_dotenv, find_dotenv
import os
from My_commands.all_commands import all_commands
from Easy_plot.My_handlers.first_plot_without_fsm import first_game_router
from Easy_plot.My_handlers.second_game_with_fsm import second_game_router, second_game_router_eng
from Easy_plot.My_handlers.commands import command_router
from Easy_plot.My_handlers.trash import trash_router
from Easy_plot.My_handlers.inline_second_game import inline_game_router

load_dotenv(find_dotenv())

bot = Bot(os.getenv('TOKEN'))

dp = Dispatcher()
dp.include_routers(command_router,
                   second_game_router,
                   second_game_router_eng,
                   first_game_router,
                   inline_game_router,
                   trash_router)


async def main():
    await bot.set_my_commands(commands=all_commands)
    await dp.start_polling(bot)


run(main())
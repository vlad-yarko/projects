from dotenv import load_dotenv, find_dotenv
import os
from asyncio import run
from aiogram import Bot, Dispatcher, F
from my_commands.all_cmds import cmds
from Handlers.all_chats import router1, router2, admin_router, fsm_router, callback_router
from Handlers.second_fsm import second_fsm_router
from aiogram.fsm.strategy import FSMStrategy
from Handlers.all_other_updates import special_router
from Handlers.with_middlewares import middwar
from aiogram.types import Message
from aiogram.filters import Command

load_dotenv(find_dotenv())
from aiogram_python_hub_studio.Handlers.handlers_s_a import router, start_admin_router, super_admin

from Databases.engine import async_main

from aiogram_python_hub_studio.Handlers.handlers_a import test_router

max = "8035020430:AAH5o2TGs9gjjABdIIdiJ1QxW1ayYIo_lNA"

bot = Bot(token='7426482957:AAEa-VcXtr8XMRmhQdc9ISm9KSeItxayRis')
# bot = Bot(token=os.getenv('TOKEN'))
bot.all_administrators = []
dp = Dispatcher(fsm_strategy=FSMStrategy.USER_IN_CHAT)

# dp.include_routers(router, super_admin)

dp.include_router(test_router)

# dp.include_router(super_admin)

# dp.include_router(middwar)
# dp.include_router(special_router)
#dp.include_routers(special_router, admin_router, fsm_router, router1, router2, callback_router)
ALLOWED_UPDATES = ['message', 'edited_message', 'callback_query']


# @dp.message(Command('start'))
# async def start(message: Message):
#     await message.answer(f"{message.from_user.id}, YOUR TELEGRAM IS DEAD")
#
#
# @dp.message()
# async def send(message: Message):
#     while True:
#         await bot.send_message(661433950, 'YEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEP')


@dp.message(F.photo)
async def send_file_id_photo(message: Message):
    await message.answer(message.photo[-1].file_id)


async def main():
    await async_main()
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=cmds)
    await bot.set_my_name("MY NAME IS DRAGO!!!")
    await bot.set_my_description('AHAHAHAHAHAHAHAHAHAH')
    await bot.set_my_short_description('a;fcn;jkcasda cfpahacr uafphaucafrjoi;')
    await dp.start_polling(bot, allowed_updates=ALLOWED_UPDATES)


run(main())
from aiogram import Router, F
from aiogram_python_hub_studio.My_middlewares.all_mid import CounterTextS, CounterPhoto, CounterText
from aiogram.types import Message
from aiogram.filters import Command

middwar = Router()
#middwar.message.middleware(CounterTextS())
middwar.message.middleware(CounterText())
middwar.message.middleware(CounterPhoto())


# @middwar.message(Command('counter'))
# async def show_counter(message: Message, counter):
#     await message.answer(str(counter))


@middwar.message(F.text)
async def text_counter(message: Message, counter_text):
    await message.answer(f'text {counter_text}')


@middwar.message(F.photo)
async def photo_counter(message: Message, counter_photo):
    await message.reply(f'photo {counter_photo}')



from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

router = Router()


@router.message(Command('start'))
async def start(message: Message):
    await message.answer("""
Hello my friend!
I am telegram bot that likes everything you send me!
I am ready bro!
""")


@router.message(F.text)
async def text(message: Message):
    await message.reply('Nice message bro')


@router.message(F.photo)
async def photo(message: Message):
    await message.reply('Nice photo bro')


@router.message(F.audio)
async def audio(message: Message):
    await message.reply('Nice audio bro')


@router.message(F.video)
async def video(message: Message):
    await message.reply('Nice video bro')


@router.message(F.animation)
async def animation(message: Message):
    await message.reply('Nice GIF bro')


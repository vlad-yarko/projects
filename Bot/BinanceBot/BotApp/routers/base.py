from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, StateFilter


router = Router()


@router.message(Command('start'))
async def start_hand(message: Message):
    await message.answer('adsf')


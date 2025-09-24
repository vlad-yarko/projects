from aiogram import Router
from aiogram.types import Message

trash_router = Router()


@trash_router.edited_message()
@trash_router.message()
async def trash(message: Message):
    await message.reply("Incorrect message")

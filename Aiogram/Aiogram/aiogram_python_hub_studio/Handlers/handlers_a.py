from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InputMediaPhoto
from aiogram_python_hub_studio.Bottomns.hand_a_inl import choice, choice1

test_router = Router()


@test_router.message(Command('start'))
async def start_bot(message: Message):
    # await message.answer_photo('AgACAgIAAxkBAAIJ2WdLFA4NQjzBOQJXjU5H4-iJXHI4AAJ86DEb6YpZSoEo--DmYdhDAQADAgADeAADNgQ', caption='Hello bro',
    #                            reply_markup=choice)
    await message.answer('I am aiogram')


@test_router.callback_query(F.data == 'left')
async def right(callback: CallbackQuery):
    await callback.message.edit_media(InputMediaPhoto(media='AgACAgIAAxkBAAIJ2WdLFA4NQjzBOQJXjU5H4-iJXHI4AAJ86DEb6YpZSoEo--DmYdhDAQADAgADeAADNgQ',
                                                      caption='You chose right side'))
    # await callback.message.edit_media(InputMediaPhoto(caption='lolo', media=''))


@test_router.callback_query()
async def lo(message: Message):
    await message.answer("Hello from aiogram")
    print(message.text)
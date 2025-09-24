from aiogram import Router, Bot, F
from proj.Middlewares.all_m import IsAdmin
from proj.Databases.engine import main_session
from aiogram.filters import Command
from aiogram.types import Message
from proj.Databases.requests import orm_all_chats


admin_router = Router()
admin_router.message.outer_middleware(IsAdmin(main_session))


# @admin_router.message(Command('spam_text'))
# async def admin_spam(message: Message, session, bot: Bot):
#     data = await orm_all_chats(session)
#     for chat in data:
#         await bot.send_message(chat, message.text)


@admin_router.message(F.text)
async def admin_spam(message: Message, session, bot: Bot):
    data = await orm_all_chats(session)
    for chat_id in data:
        await bot.send_message(chat_id, message.text)

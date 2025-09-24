from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from proj.Middlewares.db import CreateConnDB
from proj.Databases.engine import main_session
from proj.Databases.requests import orm_user
from proj.Middlewares.all_m import IsPrivate


command_router = Router()
command_router.message.middleware(CreateConnDB(main_session))
command_router.message.outer_middleware(IsPrivate())


@command_router.message(Command('start'))
async def start_bot(message: Message, session):
    await orm_user(session, message.from_user.id, message.chat.id)
    await message.answer('Hello my dear friend, you will regret that you started bot')


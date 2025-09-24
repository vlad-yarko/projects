from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

from src.telegram.bot_app.databases.engine import main_session
from src.telegram.bot_app.databases.requests import orm_find_user


class CreateConnDB(BaseMiddleware):
    def __init__(self):
        pass

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]
    ):
        async with main_session() as session:
            data['session'] = session
            return await handler(event, data)


class IsAdmin(BaseMiddleware):
    def __init__(self):
        pass

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]
    ):
        async with main_session() as session:
            user = await orm_find_user(session, event.from_user.id)
            if user.is_admin:
                data['session'] = session
                return await handler(event, data)

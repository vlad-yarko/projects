from aiogram import BaseMiddleware
from typing import Dict, Any, Awaitable, Callable
from aiogram.types import TelegramObject
from proj.Databases.requests import orm_is_admin


class IsAdmin(BaseMiddleware):
    def __init__(self, main_session):
        self.main_session = main_session

    async def __call__(self,
                        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
                        event: TelegramObject,
                        data: Dict[str, Any]
                       ):
        async with self.main_session() as session:
            res = await orm_is_admin(session, event.from_user.id)
            if res:
                data['session'] = session
                return await handler(event, data)


class IsPrivate(BaseMiddleware):
    def __init__(self):
        pass

    async def __call__(self,
                        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
                        event: TelegramObject,
                        data: Dict[str, Any]
                       ):
        if event.chat.type == 'private':
            return await handler(event, data)
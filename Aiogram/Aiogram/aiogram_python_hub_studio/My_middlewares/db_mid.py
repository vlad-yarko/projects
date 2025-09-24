from aiogram import BaseMiddleware
from typing import Any, Callable, Dict, Awaitable
from aiogram.types import TelegramObject
from sqlalchemy import select
from aiogram_python_hub_studio.Databases.models import Admin, SuperAdmin
from aiogram_python_hub_studio.Databases.requests import orm_is_super_admin


class CreateSessionDB(BaseMiddleware):
    def __init__(self, main_session):
        self.main_session = main_session

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]):
        async with self.main_session() as session:
            data['session'] = session
            return await handler(event, data)


class IsAdmin(BaseMiddleware):
    def __init__(self, main_session):
        self.main_session = main_session

    async def __call__(self,
                       handler : Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
                       event: TelegramObject,
                       data: Dict[str, Any]
                       ):
        async with self.main_session() as session:
            d = await session.execute(select(Admin).where(Admin.tg_id == str(event.from_user.id)))
            result = d.scalar()
            if result:
                return await handler(event, data)


class IsSuperAdmin(BaseMiddleware):
    def __init__(self, main_session):
        self.main_session = main_session

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]
    ):
        async with self.main_session() as session:
            d = await session.execute(select(SuperAdmin).where(SuperAdmin.tg_id == str(event.from_user.id)))
            result = d.scalar()
        if result:
            data['session'] = session
            return await handler(event, data)



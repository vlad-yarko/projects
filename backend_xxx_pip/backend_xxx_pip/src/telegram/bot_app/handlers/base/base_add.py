from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.databases.requests import orm_find_user, orm_register_user


async def register_user(session: AsyncSession, tg_id):
    user = await orm_find_user(session, tg_id)
    if not user:
        await orm_register_user(session, tg_id)

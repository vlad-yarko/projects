from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert
from proj.Databases.models import User, Admin


async def orm_user(session: AsyncSession, t_id: int, chat_id):
    data = await session.execute(select(User).where(User.tg_id == t_id))
    result = data.scalar()
    if not result:
        session.add(User(
            tg_id=t_id,
            chat_id=chat_id
        ))
        await session.commit()


async def orm_is_admin(session: AsyncSession, tg_id: int):
    data = await session.execute(select(Admin).where(Admin.tg_id == tg_id))
    if data:
        return data.scalar()


async def orm_all_chats(session: AsyncSession):
    data = await session.execute(select(User.chat_id))
    return data.scalars()
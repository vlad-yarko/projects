from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession
from aiogram_python_hub_studio.Databases.models import UserStart, InfoUser, Admin, SuperAdmin
from aiogram.types import Message


async def write_user_to_db(message: Message, session: AsyncSession):
    data = select(UserStart)
    query = data.where(UserStart.tg_id == message.from_user.id)
    result = await session.execute(query)
    user = result.scalar()

    if not user:
        session.add(
            UserStart(
                tg_id=message.from_user.id,
                username=message.from_user.username
            )
        )
        await session.commit()
    else:
        await message.answer(f"""
{user.tg_id}
{user.username}
""")


async def return_all_users(session: AsyncSession):
    data = await session.execute(select(UserStart.username))
    result = data.scalars()
    return '\n'.join(result)


async def is_user_registered(session: AsyncSession, tg_id: str):
    data = await session.execute(select(InfoUser).where(InfoUser.tg_id == tg_id))
    result = data.scalar()

    return result


async def orm_is_admin(session: AsyncSession, tg_id: str):
    data = await session.execute(select(Admin).where(Admin.tg_id == tg_id))
    return data.scalar()


async def orm_add_admin(session: AsyncSession, id, un):
    session.add(
        Admin(
            tg_id=id,
            username=un
        )
    )
    await session.commit()


async def orm_del_admin(session: AsyncSession, id: str):
    username = await session.execute(select(Admin.username).where(Admin.tg_id == id))
    await session.execute(delete(Admin).where(Admin.tg_id == id))
    await session.commit()
    return username.scalar()


async def orm_is_super_admin(session: AsyncSession, id: str):
    result = await session.execute(select(SuperAdmin).where(SuperAdmin.tg_id == id))
    return result.scalar()


async def orm_change_username(session: AsyncSession, id: str, new_username: str):
    await session.execute(update(Admin).where(Admin.tg_id == id).values(username=new_username))
    await session.commit()


async def orm_all_admins(session: AsyncSession):
    data = await session.execute(select(Admin))
    return data.scalars()


async def orm_is_adm(session: AsyncSession, tg_id):
    res = await session.execute(select(Admin).where(Admin.tg_id == str(tg_id)))
    return res.scalar()


async def orm_inl_edit_un(session: AsyncSession, tg_id, new_us):
    await session.execute(update(Admin).where(Admin.tg_id == str(tg_id)).values(username=new_us))
    await session.commit()

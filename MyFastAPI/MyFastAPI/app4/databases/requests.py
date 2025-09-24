from sqlalchemy import select, insert, update
from app4.databases.models import User


async def orm_find_account(user_name: str, session):
    data = await session.execute(select(User).where(User.username == user_name))
    u = data.scalar()
    return u


async def orm_create_account(username: str, password, session):
    await session.execute(insert(User)
                          .values(username=username,
                                  password=password))
    await session.commit()


async def orm_update_profile_image(username: str, image_path, session):
    await session.execute(update(User).where(User.username == username).values(image_path=image_path))
    await session.commit()

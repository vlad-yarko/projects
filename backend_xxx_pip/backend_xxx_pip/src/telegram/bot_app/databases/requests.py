from sqlalchemy import select, insert, update, and_
from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.databases.models import MyProduct, User, Category

# from src.telegram.databases.models import User, TGProduct, Yep
#
#
# # async def orm_is_admin(session, tg_id):
# #     data = await session.execute(select(User).where(User.tg_id == tg_id))
# #     user = data.scalar()
# #     if not user is None:
# #         if user._is_admin:
# #             return True
# #         else:
# #             return False
# #     else:
# #         return False
#
#
# # async def orm_add_trash(caption, photo):
# #     async with main_session() as session:
# #         await session.execute(insert(Yep).values(caption=caption, photo=photo))
# #         await session.commit()
# #         # await session.execute(delete(Yep).where(Yep.caption == ""))
# #         # await session.commit()


async def orm_add_product(session: AsyncSession, photo, source, title, size, description, price, state, available):
    await session.execute(insert(MyProduct).values(source=source,
                                                   title=title,
                                                   size=size,
                                                   description=description,
                                                   price=price,
                                                   state=state,
                                                   available=available,
                                                   image=photo))
    # await session.execute(insert(MyImage).values(data=photo, product_id=3))
    await session.commit()


async def orm_find_user(session: AsyncSession, tg_id: int):
    user_data = await User.get_by_tg_id(session, tg_id)
    # user_data = await session.execute(select(User).where(User.tg_id == tg_id))
    return user_data


async def orm_register_user(session: AsyncSession, tg_id: int):
    await User.create(session, tg_id=tg_id)


async def orm_all_categories(session: AsyncSession):
    categories = await Category.all(session)
    return categories


async def orm_get_products(smtp: list, session: AsyncSession):
    data = await session.execute(select(
        MyProduct, Category
    ).where(
        and_(
            *smtp
        )
    ).join(Category, Category.id == MyProduct.category_id))
    return data.all()

from connect import session_fabric
from sqlalchemy import select, insert, update, delete, func, and_
from models import User, Order, Worker
from asyncio import run
from sqlalchemy.orm import aliased


async def orm_add_user():
    async with session_fabric() as session:
        await session.execute(insert(User).values(
            user_name='Emily'
        ))
        await session.execute(insert(User).values(
            user_name='Lucy',
            balance=50000
        ))
        await session.commit()

# run(orm_add_user())


async def orm_add_orders():
    async with session_fabric() as session:
        await session.execute(insert(Order).values(
            order_name='jojo',
            user_id=1
        ))
        await session.execute(insert(Order).values(
            order_name='poko',
            user_id=3
        ))
        await session.execute(insert(Order).values(
            order_name='lolo',
            user_id=1
        ))
        await session.commit()


# run(orm_add_orders())


async def orm_select_users():
    async with session_fabric() as session:
        data = await session.execute(select(User).select_from(User).where(and_(User.user_id == 1, User.user_name == 'John')).group_by(Worker.category_name).order_by(Worker.salary))
        print(data.scalars().all())


# run(orm_select_users())


async def orm_salary_category():
    async with session_fabric() as session:
        data = await session.execute(select(Worker.category_name,
                                            func.sum(Worker.salary).label('sum_salary'))
                                     .group_by(Worker.category_name)
                                     .having(func.sum(Worker.salary) > 20000)
                                     .order_by(func.sum(Worker.salary)))
        print(data.all())


# run(orm_salary_category())


async def orm_join_user_orders():
    async with session_fabric() as session:
        u = aliased(User)
        o = aliased(Order)
        data = await session.execute(select(u.user_id, u.user_name, u.balance, o.order_id, o.order_name)
                                     .join(o, o.user_id == u.user_id, isouter=True).order_by(u.user_id))
        for i in data.all():
            print(*i)

#
# run(orm_join_user_orders())



async def orm_add_worker():
    async with session_fabric() as session:
        await session.get(Worker)



run(orm_add_worker())
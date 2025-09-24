from connect import session_fabric
from sqlalchemy import select, update, delete, insert
from models import Student, StudentCourse, Course, UserBank, Card, Order
from asyncio import run
from sqlalchemy.orm import joinedload, selectinload


async def orm_select_relationship_user_info():
    async with session_fabric() as session:
        data = await session.execute(select(UserBank)
                                     .options(selectinload(UserBank.order)))
        print(data.scalars().all()[0].order[0].order_id)


# run(orm_select_relationship_user_info())


async def orm_select_user_lazy():
    async with session_fabric() as session:
        data = await session.execute(select(UserBank).where(UserBank.user_id == 1))
        user = data.scalar()
        print(user.order)
        print(user.card.card_id)


# run(orm_select_user_lazy())


async def orm_select_students_lazy():
    async with session_fabric() as session:
        data = await session.execute(select(Student))
        for i in data.scalars():
            for j in i.courses:
                print(i.student_id, i.first_name, j.course_id, j.name)


# run(orm_select_students_lazy())


async def orm_select_students_normal():
    async with session_fabric() as session:
        data = await session.execute(
            select(Student)
            .options(selectinload(Student.courses))
        )
        for i in data.scalars():
            for j in i.courses:
                print(i.student_id, i.first_name, j.course_id, j.name)


run(orm_select_students_normal())
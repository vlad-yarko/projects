import asyncio

from models import UserBank, Card, Order, Student, Course, StudentCourse
from connect import session_fabric

from sqlalchemy import select, insert, update, delete, func, desc, asc


async def orm_add_users():
    async with session_fabric() as session:
        user1 = UserBank(first_name='John')
        user2 = UserBank(first_name='Connor')
        session.add_all([user1, user2])
        await session.commit()


# asyncio.run(orm_add_users())


async def orm_add_cards():
    async with session_fabric() as session:
        card1 = Card(card_name='puk', user_id=1)
        card2 = Card(card_name='puk', user_id=2)
        session.add_all([card1, card2])
        await session.commit()


# asyncio.run(orm_add_cards())


async def orm_select_users_with_cards_orders():
    async with session_fabric() as session:
        data = await session.execute(select(Order.order_name, Order.order_id, UserBank.user_id, UserBank.first_name, Card.card_id, Card.card_name).join(Card, Card.user_id == UserBank.user_id).join(Order, Order.user_id == UserBank.user_id).order_by(Order.order_id))
        print(data.all())


# asyncio.run(orm_select_users_with_cards_orders())


async def orm_add_orders():
    async with session_fabric() as session:
        order1 = Order(order_name='puk', user_id=1)
        order2 = Order(order_name='puk', user_id=2)
        order3 = Order(order_name='out', user_id=1)
        session.add_all([order1, order2, order3])
        await session.commit()


# asyncio.run(orm_add_orders())


async def orm_add_students():
    async with session_fabric() as session:
        student1 = Student(first_name='John', last_name='John')
        student2 = Student(first_name='Lucy', last_name='John')
        student3 = Student(first_name='Connor', last_name='John')
        student4 = Student(first_name='Vlad', last_name='John')
        student5 = Student(first_name='Emily', last_name='John')
        students = [student1, student2, student3, student4, student5]
        session.add_all(students)
        await session.commit()

# asyncio.run(orm_add_students())


async def orm_add_courses():
    async with session_fabric() as session:
        course1 = Course(name='Generation of Python for beginners')
        course2 = Course(name='Generation of Python middle')
        course3 = Course(name='Generation of Python for professionals')
        course4 = Course(name='Generation of Python SQL')
        course5 = Course(name='Generation of Python for OOP')
        courses = [course1, course2, course3, course4, course5]
        session.add_all(courses)
        await session.commit()


# asyncio.run(orm_add_courses())


async def orm_add_students_courses():
    async with session_fabric() as session:
        s_c1 = StudentCourse(student_id=1, course_id=1)
        s_c2 = StudentCourse(student_id=1, course_id=3)
        s_c3 = StudentCourse(student_id=1, course_id=4)
        s_c4 = StudentCourse(student_id=3, course_id=1)
        s_c5 = StudentCourse(student_id=3, course_id=5)
        s_c6 = StudentCourse(student_id=4, course_id=1)
        s_c7 = StudentCourse(student_id=4, course_id=3)
        s_c8 = StudentCourse(student_id=4, course_id=4)
        s_c9 = StudentCourse(student_id=5, course_id=5)
        s_c10 = StudentCourse(student_id=5, course_id=1)
        student_courses = [s_c1, s_c2, s_c3, s_c4, s_c5, s_c6, s_c7, s_c8, s_c9, s_c10]
        session.add_all(student_courses)
        await session.commit()


# asyncio.run(orm_add_students_courses())


async def orm_get_students_courses():
    async with session_fabric() as session:
        data = await session.execute(select(Student.student_id, Student.first_name, Course.course_id, Course.name)
                                     .select_from(Student)
                                     .join(StudentCourse, StudentCourse.student_id == Student.student_id)
                                     .join(Course, Course.course_id == StudentCourse.course_id)
                                     .order_by(desc(Student.student_id))
                                     .limit(2))
        print("student_id | first_name | course_id | title")
        for student in data.all():
            print(' | '.join(map(str, student)))


# asyncio.run(orm_get_students_courses())


# async def orm_insert_user():
#     async with session_fabric() as session:
#         await session.execute(insert(UserBank))


async def orm_get_students_courses_repr():
    async with session_fabric() as session:
        data = await session.execute(select(Student)
                                     .select_from(Student)
                                     .join(StudentCourse, StudentCourse.student_id == Student.student_id)
                                     .join(Course, Course.course_id == StudentCourse.course_id)
                                     .order_by(desc(Student.student_id))
                                     .limit(2))
        print(data.scalars().all())


# asyncio.run(orm_get_students_courses_repr())


async def orm_subquery():
    async with session_fabric() as session:
        subquery = select(UserBank.first_name)
        data = await session.execute(select(Student)
                                     .where(Student.first_name.in_(subquery)))
        print(data.all())


asyncio.run(orm_subquery())

from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, relationship
from sqlalchemy import String, Integer, ForeignKey, Text, PrimaryKeyConstraint


class Base(DeclarativeBase):

    def __repr__(self):
        return f"{self.__class__.__name__}, {self.__tablename__}"


class UserBank(Base):
    __tablename__ = 'bank_users'

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)

    card: Mapped["Card"] = relationship(back_populates='user', uselist=False, lazy='joined')
    order: Mapped[list['Order']] = relationship(back_populates='user', uselist=True, lazy='selectin')

    def __repr__(self):
        return f"{self.__class__.__name__}, PK={self.user_id}"


class Card(Base):
    __tablename__ = 'cards'

    card_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    card_name: Mapped[str] = mapped_column(String(50), nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('bank_users.user_id', ondelete='CASCADE'))

    user: Mapped["UserBank"] = relationship(back_populates='card', uselist=False, lazy='joined')


class Order(Base):
    __tablename__ = 'orders'

    order_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    order_name: Mapped[str] = mapped_column(Text)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('bank_users.user_id', ondelete='CASCADE'))

    user: Mapped['UserBank'] = relationship(back_populates='order', uselist=False, lazy='joined')


class Student(Base):
    __tablename__ = 'students'

    student_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)

    courses: Mapped[list['Course']] = relationship('Course', back_populates='students',
                                                   secondary='students_courses', lazy='selectin')

    def __repr__(self):
        return f"{self.__class__.__name__}, first_name={self.first_name}"


class Course(Base):
    __tablename__ = 'courses'

    course_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)

    students: Mapped[list['Student']] = relationship('Student', back_populates='courses',
                                                     secondary='students_courses', lazy='selectin')


class StudentCourse(Base):
    __tablename__ = 'students_courses'

    student_id: Mapped[int] = mapped_column(Integer, ForeignKey('students.student_id'))
    course_id: Mapped[int] = mapped_column(Integer, ForeignKey('courses.course_id'))

    __table_args__ = (
        PrimaryKeyConstraint('student_id', 'course_id', name='secondary_table_pk'),
    )
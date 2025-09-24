from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, relationship
from sqlalchemy import Integer, String, Float, CheckConstraint, Text, ForeignKey


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_name: Mapped[str] = mapped_column(String(69), nullable=False)
    balance: Mapped[float] = mapped_column(Float, CheckConstraint('balance >= 0'), default=0)


class Order(Base):
    __tablename__ = 'orders'

    order_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_name: Mapped[str] = mapped_column(Text, nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.user_id', ondelete='CASCADE'))


class Worker(Base):
    __tablename__ = 'workers'

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    salary: Mapped[int] = mapped_column(Integer, nullable=False)
    category_name: Mapped[str] = mapped_column(String(100), nullable=False)


class UserBank(Base):
    __tablename__ = 'bank_users'

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    card_id: Mapped[int] = mapped_column(Integer, ForeignKey('cards.card_id', ondelete='CASCADE'))

    card: Mapped["Card"] = relationship('Card', back_populates='card_id', uselist=False)


class Card(Base):
    __tablename__ = 'cards'

    card_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    card_name: Mapped[str] = mapped_column(String(50), nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('bank_users.user_id', ondelete='CASCADE'))

    user: Mapped["UserBank"] = relationship("UserBank", back_populates='user_id', uselist=False)

from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from sqlalchemy import Text, String, Integer, BigInteger


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'Users'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tg_id = mapped_column(BigInteger)
    chat_id = mapped_column(BigInteger)


class Admin(Base):
    __tablename__ = 'Admins'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tg_id = mapped_column(BigInteger)
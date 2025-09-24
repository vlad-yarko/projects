from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, ForeignKey
from typing import Annotated


class Base(DeclarativeBase):
    pass


pk = Annotated[int, mapped_column(Integer, primary_key=True, nullable=False)]


class User(Base):
    __tablename__ = 'users'

    id: Mapped[pk]
    name: Mapped[str] = mapped_column(String(50), nullable=False)


class Order(Base):
    __tablename__ = 'orders'

    id: Mapped[pk]
    product_name: Mapped[str] = mapped_column(String(50), nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id', ondelete='CASCADE'))
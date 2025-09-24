from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, Text, String, Float, CheckConstraint


class Base(DeclarativeBase):
    # def __repr__(self):
    #     return f"{self.__name__} - Ruslanchik"
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    password: Mapped[bytes] = mapped_column(nullable=False)
    image_path = mapped_column(Text, default='img.png')

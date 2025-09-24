from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from sqlalchemy import Integer, String, Text


class Base(DeclarativeBase):
    def __repr__(self):
        return f"{self.__name__} - Flask"


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(69), nullable=False)
    last_name: Mapped[str] = mapped_column(String(69), nullable=False)
    password: Mapped[str] = mapped_column(Text)
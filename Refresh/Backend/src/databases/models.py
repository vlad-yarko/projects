from sqlalchemy import Integer, String, select, insert
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncSession

from ..databases.engine import main_session


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    password: Mapped[bytes] = mapped_column(nullable=False)

    @classmethod
    async def register_user(cls, username: str, password: bytes) -> None:
        async with main_session() as session:
            await session.execute(insert(cls).values(
                username=username,
                password=password
            ))
            await session.commit()

    @classmethod
    async def is_user(cls, username: str):
        async with main_session() as session:
            user = await session.execute(select(cls).where(cls.username == username))
            user = user.scalar()
            if user:
                return user
            return None

from sqlalchemy import String, Integer, LargeBinary, select, and_
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from sqlalchemy.ext.asyncio import AsyncSession

from src.databases.engine import main_session


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(50), nullable=False)
    password: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)

    @classmethod
    async def is_user(cls, session: AsyncSession, username: str, email: str) -> tuple[bool, str]:
        user = await session.execute(select(cls).where(cls.username == username))
        if user:
            return False, 'Username is already taken'
        user = await session.execute(select(cls).where(cls.email == email))
        if user:
            return False, 'Email is already taken'
        return True, ''

    @classmethod
    async def login_user(cls, session: AsyncSession, username: str, password: bytes) -> tuple[bool, str]:
        user = await session.execute(select(cls).where(cls.username == username))
        if user:
            user = await session.execute(select(cls).where(cls.password == password))
            if user:
                return True, ''
            return False, 'Incorrect password'
        return False, 'Incorrect username'

    @classmethod
    async def create_user(cls, username: str, password: bytes, email: str) -> None:
        async with main_session() as session:
            user = cls(
                username=username,
                password=password,
                email=email
            )
            session.add(user)
            await session.commit()

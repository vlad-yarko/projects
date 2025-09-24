import asyncio

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from models import Base


url = "postgresql+asyncpg://postgres:1234@localhost:5432/my_migrations"


engine = create_async_engine(url=url, echo=True)

session_fabric = async_sessionmaker(bind=engine)


async def start_engine():
    async with engine.connect() as conn:
        await conn.run_sync(Base.metadata.create_all)
        await conn.commit()


asyncio.run(start_engine())
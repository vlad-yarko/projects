from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from models import Base
from asyncio import run

async_engine = create_async_engine(url="postgresql+asyncpg://postgres:1234@localhost:5432/my_flask")
async_session_fabric = async_sessionmaker(bind=async_engine)


sync_engine = create_engine(url="postgresql+psycopg2://postgres:1234@localhost:5432/my_flask")
sync_session_fabric = sessionmaker(bind=sync_engine)


async def create():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# run(create())
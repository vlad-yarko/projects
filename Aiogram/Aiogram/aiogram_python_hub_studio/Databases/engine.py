import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from aiogram_python_hub_studio.Databases.models import Base

engine = create_async_engine(url=os.getenv('DB'), echo=True)

async_session = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=True)


async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from proj.Databases.models import Base
import os


engine = create_async_engine(url=os.getenv('DB'), echo=True)

main_session = async_sessionmaker(bind=engine, class_=AsyncSession)


async def db_engine():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

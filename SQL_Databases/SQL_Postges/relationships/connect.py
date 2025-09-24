from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from relationships.models import Base
from asyncio import run

engine = create_async_engine(url='postgresql+asyncpg://postgres:1234@localhost:5432/bank', echo=True)

session_fabric = async_sessionmaker(bind=engine)


async def start_engine():
    async with engine.connect() as conn:
        await conn.run_sync(Base.metadata.create_all)
        await conn.commit()


# run(start_engine())
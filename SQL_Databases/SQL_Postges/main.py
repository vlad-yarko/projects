from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import asyncio
async_engine = create_async_engine(url='postgresql+asyncpg://postgres:1234@localhost:5432/sqlalchemy_db', echo=True)

async_session_fabric = async_sessionmaker(bind=async_engine)

from models_imperative import metadata_obj


async def engine_begin():
    async with async_engine.connect() as conn:
        await conn.run_sync(metadata_obj.create_all)
        await conn.commit()

#
# async def select_all():
#     async with async_session_fabric() as session:
#         res = await session.execute(text("SELECT * FROM person WHERE (id = 1 OR last_name = 'Med') AND first_name = 'John'"))
#     for i in res.fetchall():
#         print(*i)



asyncio.run(engine_begin())


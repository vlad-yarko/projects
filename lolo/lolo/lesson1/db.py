from sqlalchemy import Column, Integer, String, Boolean, select
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
import asyncio


engine = create_async_engine("postgresql+asyncpg://postgres:1234@localhost:5432/fastapi_lesson")
session_fabric = async_sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Note(Base):
    __tablename__ = 'notes'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50))
    description = Column(String(250))
    done = Column(Boolean, default=False)
    
    
async def init_models():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        await conn.commit()
        

# asyncio.run(init_models())


async def get_db():
    # if session_fabric is None:
    #     raise Exception("DATABASE IS NOT CONNECTED")
    # session = session_fabric()
    
    # try:
    #     yield session
    # # except Exception:
    # #     await session.rollback()
    # finally:
    #     await session.close()
    async with session_fabric() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            print(f"DB session error: {e}")
            raise




# async def test_connection():
#     engine = create_async_engine("postgresql+asyncpg://postgres:1234@localhost:5432/fastapi_lesson")
#     try:
#         async with engine.connect() as conn:
#             result = await conn.execute(select(Note))
#             print(result.scalars().all())
#     except Exception as e:
#         print(f"Connection error: {e}")

# asyncio.run(test_connection())

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
# import asyncio
# from app2.databases.models import Base


engine = create_async_engine(url='postgresql+asyncpg://postgres:1234@localhost:5432/my_fastapi')
main_session = async_sessionmaker(bind=engine)


# async def create_models():
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)
#         await conn.commit()
#
#
# asyncio.run(create_models())
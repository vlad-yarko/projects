from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

engine = create_async_engine(url='postgres+asyncpg://postgres:1234@localhost:5432/project')
main_session = async_sessionmaker(bind=engine)

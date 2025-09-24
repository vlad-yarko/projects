from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from src.telegram.config import DATABASE


engine = create_async_engine(url=DATABASE)
main_session = async_sessionmaker(bind=engine, class_=AsyncSession)

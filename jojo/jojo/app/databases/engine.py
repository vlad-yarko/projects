from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession
from dotenv import load_dotenv, find_dotenv

import os


load_dotenv(find_dotenv())


engine = create_async_engine(url=os.getenv('DB'))
session_fabric = async_sessionmaker(bind=engine)

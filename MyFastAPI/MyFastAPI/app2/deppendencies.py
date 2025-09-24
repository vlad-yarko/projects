from app2.databases.engine import main_session
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends


async def create_session():
    async with main_session() as session:
        yield session


Session = Annotated[AsyncSession, Depends(create_session)]
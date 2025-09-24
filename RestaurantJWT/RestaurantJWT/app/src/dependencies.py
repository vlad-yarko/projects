from fastapi import Depends, Query
from typing import Annotated
from app.src.databases.engine import main_session
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.templating import Jinja2Templates


async def connect_db():
    async with main_session() as session:
        yield session


Session = Annotated[AsyncSession, Depends(connect_db)]


def find_mode(mode: str | None = Query(default=None)):
    return mode


Mode = Annotated[str | None, Depends(find_mode)]


def find_sort(sort: str | None = Query(default=None)):
    return sort


Sort = Annotated[str | None, Depends(find_sort)]

templates = Jinja2Templates(directory='app/src/templates')

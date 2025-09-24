from fastapi.templating import Jinja2Templates
from fastapi import Depends
from fastapi.responses import RedirectResponse

from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession

from app4.databases.engine import main_session


templates = Jinja2Templates(directory='app/templates')


async def connect_db():
    async with main_session() as session:
        yield session


Session = Annotated[AsyncSession, Depends(connect_db)]


def home_response(key: str,
                  value: str) -> RedirectResponse:
    response = RedirectResponse(
        url=f"/",
        status_code=302
    )
    response.set_cookie(key=key, value=value, max_age=1)
    return response


def custom_response(url: str,
                    key: str,
                    value: str) -> RedirectResponse:
    response = RedirectResponse(
        url=f"{url}",
        status_code=302
    )
    response.set_cookie(key=key, value=value, max_age=1)
    return response

from typing import Annotated

from fastapi import Depends

from src.api.dependencies.db import DBSession
        

async def post_create(session: DBSession):
    pass

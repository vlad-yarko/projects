from typing import Annotated

from fastapi import Depends, Query

from src.enums.lesson import LessonEnum


async def get_lessons(
    filter: LessonEnum = Query(...),
    id: int = Query(...)
):
    return "hello"


lessons = Annotated[str, Depends(get_lessons)]


async def delete_lessons(id: int = Query(...)):
    return

del_lessons = Annotated[None, Depends(delete_lessons)]


async def update_lessons():
    pass


update_lessons = Annotated[None, Depends(update_lessons)]

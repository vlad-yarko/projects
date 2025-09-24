from fastapi import APIRouter

from src.schemas.lesson import Lesson
from src.dependencies.lesson import lessons, del_lessons


router = APIRouter(
    prefix='/lessons',
    tags=['LESSONS']
)


@router.post('/create', response_model=Lesson)
async def create_lesson_hand(lesson: Lesson):
    return lesson


@router.get('/get/lesson/')
async def get_lesson_hand(lessons: lessons):
    return lessons


@router.delete('/delete/lesson')
async def delete_lesson_hand(lessons: del_lessons):
    return


@router.put('/update/lesson')
async def update_lesson_hand():
    

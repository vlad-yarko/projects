from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.utils import templates


router = APIRouter()


@router.get('/task2', response_class=HTMLResponse)
async def task1_hand(
        request: Request
):
    response = templates.TemplateResponse(
        'task2.html',
        {
            'request': request,
            'title': 'Task2',
            'n': '2'
        }
    )
    return response

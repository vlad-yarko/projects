from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.utils import templates


router = APIRouter()


@router.get('/task3', response_class=HTMLResponse)
async def task1_hand(
        request: Request
):
    response = templates.TemplateResponse(
        'task3.html',
        {
            'request': request,
            'title': 'Task3',
            'n': '3'
        }
    )
    return response

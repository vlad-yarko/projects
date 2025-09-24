from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from jose import jwt, JWTError

from app.utils import templates, custom_response
from app.config import PUBLIC_KEY


router = APIRouter()


@router.get('/', response_class=HTMLResponse)
async def home_hand(
        request: Request
):
    if token := request.cookies.get('token'):
        try:
            decode_token = jwt.decode(token=token, key=PUBLIC_KEY, algorithms='RS256')
            response = templates.TemplateResponse(
                'index.html',
                {
                    'request': request,
                    'title': 'Home page',
                }
            )
            return response
        except JWTError as e:
            return custom_response(url='/account/signup', key='error', value=f"{str(e)}")
    return custom_response(url='/account/signup', key='error', value="You are not logged in, you can create an account if you don't have")


@router.get('/task1', response_class=HTMLResponse)
async def task1_hand(
        request: Request
):
    response = templates.TemplateResponse(
        'task1.html',
        {
            'request': request,
            'title': 'Task1',
            'n': '1'
        }
    )
    return response

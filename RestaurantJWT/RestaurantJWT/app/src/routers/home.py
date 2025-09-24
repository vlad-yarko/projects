from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from app.src.dependencies import Mode, templates
from jwt import decode
from app.src.config import PUBLIC_KEY

router = APIRouter(

)


@router.get('/', response_class=HTMLResponse)
async def home_hand(request: Request, mode: Mode):

    if mode is None:
        mode = "light"

    response_data = {
        'request': request,
        'mode': mode,
        'title': 'Home page'
    }

    response = templates.TemplateResponse('index.html', response_data)

    username = ""
    token = request.cookies.get('token')
    if token:
        username = decode(jwt=token, key=PUBLIC_KEY, algorithms=['RS256'])['username']

    response.set_cookie(key='username', value=username)

    return response
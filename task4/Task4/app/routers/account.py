from app.databases.requests import orm_find_account, orm_create_account, orm_update_profile_image
from app.schemas.forms import FileSchema, LoginAccountSchema, CreateAccountSchema
from app.schemas.forms import CreateAccountSchema
from app.utils import home_response, custom_response, templates, Session
from app.config import PUBLIC_KEY, PRIVATE_KEY

from secrets import token_hex

from fastapi import APIRouter, Query, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse

from typing import Union

# from jwt import encode, decode
from jose import jwt, JWTError

from bcrypt import gensalt, hashpw, checkpw

import datetime

passw = "ymun woih qjqs wodo"


router = APIRouter(
    prefix='/account'
)


@router.get('/signup', response_class=HTMLResponse)
async def signup_hand_get(request: Request):
    return templates.TemplateResponse('signup.html', {
        'request': request,
        'title': 'Sign up'
    })


@router.post('/signup', response_class=RedirectResponse)
async def signup_hand_post(session: Session, username: str = Form(...), password: str = Form(...)):
    data = {
        'username': username,
        'password': password
    }
    try:
        user = CreateAccountSchema(**data)
        u = await user.model_async_validate()

        salt = gensalt()
        password_binary = password.encode()
        password_hash = hashpw(password_binary, salt)
        # password_hash = generate_password_hash(password)

        await orm_create_account(username=username, password=password_hash, session=session)
        return home_response(key='success', value='You signed up successfully')
    except ValueError as e:
        return custom_response(url=f'/account/signup', key='error', value=str(e))


@router.get('/login', response_class=Union[HTMLResponse, RedirectResponse])
async def login_hand_get(request: Request):
    if request.cookies.get('token'):
        return home_response(key="error", value="You are already logged in")

    data = {
        'request': request,
        'title': 'Login page'
    }

    return templates.TemplateResponse("login.html", data)


@router.post('/login', response_class=HTMLResponse)
async def login_hand_post(request: Request,
                          session: Session,
                          username: str = Form(...),
                          password: str = Form(...),
                          remember: str = Form(None)):

    data = {
        'username': username,
        'password': password
    }
    if request.cookies.get('token'):
        return home_response(key='error', value='You are already logged in')
    try:
        user = LoginAccountSchema(**data)
        await user.model_async_validate()
        u = await orm_find_account(user_name=username, session=session)

        exp = datetime.timedelta(hours=24)
        max_age = 86400
        now = datetime.datetime.utcnow()
        if remember:
            exp = datetime.timedelta(hours=120)
            max_age *= 5

        payload = {
            'sub': str(u.id),
            'username': username,
            'exp': int((now + datetime.timedelta(hours=3)).timestamp()),
            'isa': int((now).timestamp())
        }

        token = jwt.encode(
            claims=payload,
            key=PRIVATE_KEY,
            algorithm='RS256'
        )

        response = home_response(key='success', value="You logged in successfully")
        response.set_cookie(key='token', value=token, max_age=max_age)
        return response
    except Exception as e:
        return custom_response(url=f'/account/login', key='error', value=str(e))


@router.get('/logout', response_class=HTMLResponse)
async def logout_hand(request: Request):
    if request.cookies.get('token'):
        response = home_response(key='success', value="You logged out successfully")
        response.delete_cookie(key='token')
        return response
    else:
        return home_response(key='error', value='You are not logged in')


@router.get(path='/profile', response_class=HTMLResponse)
async def profile_hand(request: Request,
                       session: Session):
    token = request.cookies.get('token')
    if token:
        decoded_token = jwt.decode(token=token, key=PUBLIC_KEY, algorithms=['RS256'])
        username = decoded_token['username']
        user = await orm_find_account(user_name=username, session=session)
        img_path = user.image_path
        response = templates.TemplateResponse(
            'profile.html',
            {
                'request': request,
                'title': 'My profile',
                'image': img_path,
                'username': username
            }
        )
        return response
    else:
        return home_response(key='error', value='You are not logged in')


@router.get('/profile/update_image', response_class=HTMLResponse)
async def update_image_hand_get(request: Request):
    token = request.cookies.get('token')
    if token:
        decoded_token = jwt.decode(token=token, key=PUBLIC_KEY, algorithms=['RS256'])
        response = templates.TemplateResponse(
            'up_image.html',
            {
                'request': request,
                'title': 'Update profile image'
            }
        )
        return response
    else:
        response = RedirectResponse(
            url=f'/',
            status_code=302
        )
        response.set_cookie(key='error', value='You are not logged in', max_age=1)
        return response


@router.post('/profile/update_image', response_class=RedirectResponse)
async def update_image_hand_post(request: Request,
                                 session: Session,
                                 file: UploadFile = File(default=None)):
    token = request.cookies.get('token')
    if token:
        decoded_token = jwt.decode(token=token, key=PUBLIC_KEY, algorithms=['RS256'])
        username = decoded_token['username']
        try:
            file_form = FileSchema(file=file)
            random_hash = token_hex(16)
            file_name = random_hash + '.' + file.filename.split('.')[1]
            with open(f'app/static/user_images/{file_name}', 'wb') as f:
                f.write(file.file.read())
            await orm_update_profile_image(
                username=username,
                image_path=file_name,
                session=session
            )
            return custom_response(url=f"/account/profile", key="success", value="You updated image successfully")
        except ValueError as e:
            return custom_response(url=f'/account/profile/update_image', key='error', value=str(e))
    else:
        return custom_response(url='/account/login', key='error', value='You are not logged in')

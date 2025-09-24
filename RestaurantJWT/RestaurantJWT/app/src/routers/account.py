from app.src.databases.requests import orm_find_account, orm_create_account, orm_update_profile_image
from fastapi import APIRouter, Query, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from app.src.schemas.forms import CreateAccountSchema
from app.src.schemas.forms import FileSchema, LoginAccountSchema, CreateAccountSchema
from secrets import token_hex

from typing import Union

from app.src.utils import home_response, custom_response

from app.src.dependencies import templates, Mode, Session

from jwt import encode, decode

from app.src.config import PUBLIC_KEY, PRIVATE_KEY

from bcrypt import gensalt, hashpw, checkpw

import datetime


router = APIRouter(
    prefix='/account'
)


@router.get('/signup', response_class=HTMLResponse)
async def signup_hand_get(request: Request,
                          mode: Mode):
    return templates.TemplateResponse('signup.html', {
        'request': request,
        'mode': mode,
        'title': 'Sign up'
    })


@router.post('/signup', response_class=RedirectResponse)
async def signup_hand_post(mode: Mode, session: Session, username: str = Form(...), password: str = Form(...)):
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

        await orm_create_account(user_name=username, password=password_hash, session=session)
        return home_response(mode=mode, key='success', value='You signed up successfully')
    except ValueError as e:
        return custom_response(url=f'/account/signup', mode=mode, key='error', value=str(e))


@router.get('/login', response_class=Union[HTMLResponse, RedirectResponse])
async def login_hand_get(request: Request,
                         mode: Mode):
    if request.cookies.get('token'):
        return home_response(key="error", value="You are already logged in", mode=mode)

    data = {
        'request': request,
        'mode': mode,
        'title': 'Login page'
    }

    return templates.TemplateResponse("login.html", data)


@router.post('/login', response_class=HTMLResponse)
async def login_hand_post(request: Request,
                          mode: Mode,
                          session: Session,
                          username: str = Form(...),
                          password: str = Form(...),
                          remember: str = Form(None)):

    data = {
        'username': username,
        'password': password
    }
    if request.cookies.get('token'):
        response = RedirectResponse(
            url=f'/?mode={mode}',
            status_code=302
        )
        response.set_cookie(key='error', value="You are already logged in", max_age=1)
        return response
    try:
        user = LoginAccountSchema(**data)
        await user.model_async_validate()
        u = await orm_find_account(user_name=username, session=session)

        # exp = timedelta(days=1)
        max_age = 86400
        # now = datetime.now(UTC)
        if remember:
        #     exp = timedelta(days=5)
            max_age *= 5

        payload = {
            'sub': str(u.id),
            'username': username,
            'exp': int((datetime.datetime.utcnow() + datetime.timedelta(hours=24)).timestamp()),
            'isa': int((datetime.datetime.utcnow()).timestamp())
        }

        token = encode(
            payload=payload,
            key=PRIVATE_KEY,
            algorithm='RS256'
        )

        response = RedirectResponse(
            url=f'/?mode={mode}',
            status_code=302
        )
        response.set_cookie(key='token', value=token, max_age=40000)
        response.set_cookie(key='success', value="You logged in successfully", max_age=1)
        return response
    except Exception as e:
        response = RedirectResponse(url=f'/account/login?mode={mode}', status_code=302)
        response.set_cookie(key='error', value=str(e), max_age=1)
        return response


@router.get('/logout', response_class=HTMLResponse)
async def logout_hand(request: Request,
                      mode: Mode,
                      ):
    response = RedirectResponse(
        url=f'/?mode={mode}',
        status_code=302
    )
    if request.cookies.get('token'):
        response.delete_cookie(key='token')
        response.set_cookie(key='success', value="You logged out successfully", max_age=1)
        return response
    else:
        response.set_cookie(key='error', value='You are not logged in', max_age=1)
        return response


@router.get(path='/profile', response_class=HTMLResponse)
async def profile_hand(request: Request,
                       mode: Mode,
                       session: Session):
    token = request.cookies.get('token')
    if token:
        decoded_token = decode(jwt=token, key=PUBLIC_KEY, algorithms=['RS256'])
        username = decoded_token['username']
        user = await orm_find_account(user_name=username, session=session)
        img_path = user.image_path
        response = templates.TemplateResponse(
            'profile.html',
            {
                'request': request,
                'title': 'My profile',
                'image': img_path,
                'username': username,
                'mode': mode
            }
        )
        return response
    else:
        response = RedirectResponse(
            url=f'/?mode={mode}',
            status_code=302
        )
        response.set_cookie(key='error', value='You are not logged in', max_age=1)
        return response


@router.get('/profile/update_image', response_class=HTMLResponse)
async def update_image_hand_get(request: Request,
                                mode: Mode,):
    token = request.cookies.get('token')
    if token:
        decoded_token = decode(jwt=token, key=PUBLIC_KEY, algorithms=['RS256'])
        response = templates.TemplateResponse(
            'up_image.html',
            {
                'request': request,
                'title': 'Update profile image',
                'mode': mode
            }
        )
        return response
    else:
        response = RedirectResponse(
            url=f'/?mode={mode}',
            status_code=302
        )
        response.set_cookie(key='error', value='You are not logged in', max_age=1)
        return response


@router.post('/profile/update_image', response_class=RedirectResponse)
async def update_image_hand_post(request: Request,
                                 mode: Mode,
                                 session: Session,
                                 file: UploadFile = File(default=None)):
    token = request.cookies.get('token')
    if token:
        decoded_token = decode(jwt=token, key=PUBLIC_KEY, algorithms=['RS256'])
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
            response = RedirectResponse(
                url=f"/account/profile?mode={mode}",
                status_code=302
            )
            response.set_cookie(key="success", value="You updated image successfully", max_age=1)
            return response
        except ValueError as e:
            response = RedirectResponse(
                url=f'/account/profile/update_image?mode={mode}',
                status_code=302
            )
            response.set_cookie(key='error', value=str(e), max_age=1)
            return response
    else:
        response = RedirectResponse(
            url='/account/login',
            status_code=302
        )
        response.set_cookie(key='error', value='You are not logged in')
        return response





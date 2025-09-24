from app4.databases.requests import orm_find_account, orm_create_account, orm_update_profile_image
from app4.schemas.forms import FileSchema, LoginAccountSchema, CreateAccountSchema
from app4.schemas.forms import CreateAccountSchema
from app4.utils import home_response, custom_response, templates, Session
from app4.config import PUBLIC_KEY, PRIVATE_KEY

from secrets import token_hex

from fastapi import APIRouter, Query, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse

from typing import Union

from jwt import encode, decode

from bcrypt import gensalt, hashpw

import datetime


router = APIRouter(
    prefix='/account'
)


@router.post('/signup')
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

        await orm_create_account(username=username, password=password_hash, session=session)
        return {
            'success': 'Account created'
        }
    except ValueError as e:
        return {
            'error': str(e)
        }


@router.post('/login')
async def login_hand_post(request: Request,
                          session: Session,
                          username: str = Form(...),
                          password: str = Form(...),
                          remember: str = Form(None)):

    data = {
        'username': username,
        'password': password
    }
    # if request.cookies.get('token'):
    #     return home_response(key='error', value='You are already logged in')
    try:
        user = LoginAccountSchema(**data)
        await user.model_async_validate()
        u = await orm_find_account(user_name=username, session=session)

        # exp = datetime.timedelta(hours=24)
        # max_age = 86400
        # now = datetime.datetime.utcnow()
        # if remember:
        #     exp = datetime.timedelta(hours=120)
        #     max_age *= 5

        payload = {
            'sub': str(u.id),
            'username': username,
            'exp': int((datetime.datetime.utcnow() + datetime.timedelta(minutes=30)).timestamp()),
            'isa': int((datetime.datetime.utcnow()).timestamp())
        }

        token = encode(
            payload=payload,
            key=PRIVATE_KEY,
            algorithm='RS256'
        )

        return {
            'token': token,
            'type': 'Bearer'
        }
    except Exception as e:
        return {
            'error': str(e)
        }


@router.get('/logout')
async def logout_hand(request: Request):
    # if request.cookies.get('token'):
    #     response = home_response(key='success', value="You logged out successfully")
    #     response.delete_cookie(key='token')
    #     return response
    # else:
    #     return home_response(key='error', value='You are not logged in')
    pass




@router.get('/get_auth')
async def locked_hand(request: Request):
    return {
        'access': 'True'
    }
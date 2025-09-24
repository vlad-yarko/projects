from fastapi import HTTPException, Path, Query, BackgroundTasks, APIRouter, Cookie, Response
from fastapi.staticfiles import StaticFiles
from app2.deppendencies import Session
from app2.validators.base import UserSchema, UserLoginSchema
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, select, delete
from app2.databases.models import User
import asyncio
from werkzeug.security import check_password_hash, generate_password_hash


router = APIRouter(
    tags=['accounts'],
    prefix='/accounts'
)


async def orm_create_account(session: AsyncSession, user):
    password_hash = generate_password_hash(user.password)
    await session.execute(insert(User).values(
        name=user.username,
        password=password_hash
    ))
    await session.commit()
    print('New user')


@router.post('/sign')
async def sign_up_account(user: UserLoginSchema, session: Session, bg_tasks: BackgroundTasks):
    user_db = await session.execute(select(User).where(User.name == user.username))
    if not user_db.scalar():
        bg_tasks.add_task(orm_create_account, session, user)
        return {'message': 'success'}
    return {'message': 'Username is already taken'}


@router.post('/login')
async def login_account_hand(user: UserLoginSchema,
                             response: Response,
                             session: Session,
                             username: str = Cookie(default=None)):
    if username is None:
        data = await session.execute(select(User).where(User.name == user.username))
        user_db = data.scalar()
        if user_db:
            if check_password_hash(user_db.password, user.password):
                response.set_cookie(key='username', value=user.username, max_age=300)
                return {'message': 'You have been logged'}
            else:
                return {'message': 'Incorrect password'}
        else:
            return {'message': 'Incorrect username'}
    else:
        return {'message': 'You are already logged in'}


@router.get('/logout')
async def logout_account_hand(response: Response,
                              username: str = Cookie(default=None)):
    if username:
        response.delete_cookie(key='username')
        return {'message': 'You have been logged out'}
    else:
        return {'message': 'You are not logged in'}
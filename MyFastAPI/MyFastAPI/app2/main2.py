from fastapi import FastAPI, HTTPException, Path, Query, Depends, BackgroundTasks, Request
# from app2.deppendencies import Session
import uvicorn
from time import time
# from app2.validators.base import UserSchema
# from typing import Annotated
# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy import insert, select, delete
# from app2.databases.models import User
# import asyncio

from app2.accounts_r import account
from app2.menu_r import menu

from starlette.middleware.base import BaseHTTPMiddleware


class MyBaseMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time()
        request.state.greeting = "Hello world"
        response = await call_next(request)

        response.headers['proces_time'] = str(time() - start_time)

        return response


class OnlyHome(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path == '/':
            request.state.poop = 'My poop'
        response = await call_next(request)
        return response


# async def my_base_middleware(request: Request, call_next):
#     start_time = time()
#     request.state.greeting = "Hello world"
#     response = await call_next(request)
#
#     response.headers['proces_time'] = str(time() - start_time)
#
#     return response


app = FastAPI()
app.include_router(account.router)
app.include_router(menu.router)
app.add_middleware(OnlyHome)
app.add_middleware(MyBaseMiddleware)


# @app.middleware('http')
# async def my_base_middleware(request: Request, call_next):
#     start_time = time()
#     request.state.greeting = "Hello world"
#     response = await call_next(request)
#
#     response.headers['proces_time'] = str(time() - start_time)
#
#     return response


@app.get('/')
async def home_page(request: Request):
    return {
        'message': 'Hello world',
        'url': request.url.path,
        'method': request.method,
        'greeting': request.state.greeting,
        'poop': request.state.poop
    }


# @app.on_event('startup')
# async def startup_event():
#     print('http://127.0.0.1:8000/docs')
#
#
# @app.on_event("shutdown")
# def shutdown_event():
#     print('END')


if __name__ == '__main__':
    print('http://127.0.0.1:8000/docs')
    uvicorn.run('app2.main2:app', reload=True)

from fastapi import APIRouter, Cookie, Request, Response, Header
from app2.deppendencies import Session
from sqlalchemy import select
from app2.databases.models import Pizza
from typing import Annotated


router = APIRouter(
    tags=['menu'],
    prefix='/menu'
)


@router.get('/pizza')
async def get_pizza_hand(session: Session, request: Request):
    username = request.cookies.get('username')
    if username:
        data = await session.execute(select(Pizza))
        res = data.scalars().all()
        pizzas = dict()
        for pizza in res:
            pizzas[pizza.id] = dict()
            pizzas[pizza.id]['title'] = pizza.title
            pizzas[pizza.id]['description'] = pizza.description
            pizzas[pizza.id]['price'] = pizza.price
        return pizzas
    else:
        a = ''
        try:
            a = request.state.poop
        except AttributeError:
            a = None
        return {'message': 'You are not logged in', 'poop': a}


# @router.get('/get_user_agent_Header')
# async def user_agent_hand(response: Response,
#                           user_agent: str = Header(default=None)):
#     response.headers['my_header'] = 'Hello world'
#     return {'message': user_agent}
#
#
# @router.get('/get_user_agent_Request')
# async def user_agent_hand_two(response: Response,
#                               request: Request):
#     response.headers['my_header'] = 'Hello world'
#     user_agent = request.headers.get('user_agent')
#     return {'message': user_agent}

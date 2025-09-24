from aiogram import Router, F
from aiogram.filters import Command, StateFilter
from aiogram.types import Message, CallbackQuery

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.fsm.base_f import SearchState
from src.telegram.bot_app.middlewares.base_m import CreateConnDB
from src.telegram.bot_app.handlers.search.search_add import return_search


search_router = Router()

search_router.message.filter(SearchState.active)
search_router.callback_query.filter(SearchState.active)

search_router.message.middleware(CreateConnDB())
search_router.callback_query.middleware(CreateConnDB())


@search_router.message(F.text)
async def search_active_hand(message: Message, session: AsyncSession):
    await return_search(
        session=session,
        message=message,
        title=message.text
    )

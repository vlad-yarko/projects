from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import StateFilter

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.utils.search_utils import SearchMessageResponse
from src.telegram.bot_app.fsm.main_fsm import SearchState
from src.telegram.bot_app.middlewares.main_middlewares import CreateConnDB


router = Router()

router.message.filter(StateFilter(SearchState.active))
router.message.middleware(CreateConnDB())


@router.message(F.text)
async def search_active_hand(message: Message, session: AsyncSession):
    await SearchMessageResponse(
        message=message,
        text='',
    ).search_active_hand_response(session, message.text)

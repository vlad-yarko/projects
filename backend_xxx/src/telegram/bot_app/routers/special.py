from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

from src.telegram.bot_app.utils.special_utils import SpecialMessageResponse


router = Router()
router.message.filter(StateFilter('*'))


@router.message(Command('quit'))
async def quit_hand(message: Message, state: FSMContext):
    await SpecialMessageResponse(
        message=message,
        text='',
        state=state
    ).quit_hand_response()

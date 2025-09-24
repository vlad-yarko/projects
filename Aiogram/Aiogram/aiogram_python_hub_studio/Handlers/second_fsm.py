from aiogram import Router, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm import context, state
from aiogram.types import Message

second_fsm_router = Router()


class MyFsm(state.StatesGroup):
    act1 = state.State()
    act2 = state.State()
    act3 = state.State()


@second_fsm_router.message(Command('bio1'), StateFilter(None))
async def g(message: Message, state: context.FSMContext):
    await message.answer(await state.get_state())
    await state.set_state(MyFsm.act1)
    await message.answer(await state.get_state())


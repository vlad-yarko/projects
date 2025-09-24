from aiogram.filters import Filter
from aiogram.types import CallbackQuery, TelegramObject
from aiogram.fsm.context import FSMContext


class CallDataEq(Filter):
    def __init__(self, data: str):
        self.data = data

    async def __call__(self, callback: CallbackQuery):
        return callback.data == self.data


class CallDataStarts(Filter):
    def __init__(self, starting: str):
        self.starting = starting

    async def __call__(self, callback: CallbackQuery):
        return callback.data.startswith(self.starting)


class InCallData(Filter):
    def __init__(self, string: str):
        self.string = string

    async def __call__(self, callback: CallbackQuery):
        return self.string in callback.data


# class StateEq(Filter):
#     def __init__(self, state: FSMContext):
#         self.state = state
#
#     async def __call__(self, event: TelegramObject, state: FSMContext):
#         return self.state == await state.get_state()


class StateIn(Filter):
    def __init__(self, states: list[FSMContext]):
        self.states = states

    async def __call__(self, event: TelegramObject, state: FSMContext):
        st = await state.get_state()
        return any(st == it_st for it_st in self.states)

from aiogram.filters import Filter
from aiogram.types import CallbackQuery


class CallDataEq(Filter):
    def __init__(self, data):
        self.data = data

    async def __call__(self, callback: CallbackQuery):
        return callback.data == self.data


class CallDataStarts(Filter):
    def __init__(self, starting):
        self.starting = starting

    async def __call__(self, callback: CallbackQuery):
        return callback.data.startswith(self.starting)

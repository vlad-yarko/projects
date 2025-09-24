from aiogram.filters import Filter
from aiogram.types import Message, CallbackQuery
from Easy_plot.requirenments import L


class MessEq(Filter):
    def __init__(self, text):
        self.text = text

    async def __call__(self, message: Message):
        return self.text.lower() == message.text.lower()


class Language(Filter):
    def __init__(self, lan):
        self.lan = lan

    async def __call__(self, message: Message):
        return self.lan.lower() == L.Language.lower()


class DefaultLanguage(Filter):
    def __init__(self, lan):
        self.lan = lan

    async def __call__(self, message: Message):
        return any([self.lan.lower() == L.Language.lower(), L.Language.lower() == ''])


class DataEq(Filter):
    def __init__(self, num):
        self.num = num

    async def __call__(self, callback: CallbackQuery):
        return self.num == callback.data
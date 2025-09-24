from aiogram.filters import Filter
from aiogram.types import Message
from aiogram import Bot


class MyFilter(Filter):
    def __init__(self, lst_of_chat_types):
        self.lst_of_chat_types = lst_of_chat_types

    async def __call__(self, message: Message):
        return message.chat.type in self.lst_of_chat_types


class ContainsLow(Filter):
    def __init__(self, message_text: str):
        self.message_text = message_text

    async def __call__(self, message: Message):
        return self.message_text in message.text.lower()


class IsAdmin(Filter):
    def __init__(self):
        pass

    async def __call__(self, message: Message, bot: Bot):
        return message.from_user .id in bot.all_administrators
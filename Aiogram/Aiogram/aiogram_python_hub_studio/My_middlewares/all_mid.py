from aiogram import BaseMiddleware, F
from aiogram.types import TelegramObject
from typing import Callable, Awaitable, Any, Dict


class MyMiddleware(BaseMiddleware):
    def __init__(self):
        pass

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, any]):
        pass


class M(BaseMiddleware):
    pass


class CounterTextS(BaseMiddleware):
    def __init__(self):
        self.counter_text = 0
        self.counter_photo = 0

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]):
        if event.text:
            self.counter_photo += 1
        elif event.photo:
            self.counter_text += 1
        data['counter_photo'] = self.counter_text
        data['counter_text'] = self.counter_photo
        return await handler(event, data)



class CounterPhoto(BaseMiddleware):
    def __init__(self):
        self.counter = 0

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]):
        if event.photo:
            self.counter += 1
        data['counter_photo'] = self.counter
        return await handler(event, data)


class CounterText(BaseMiddleware):
    def __init__(self):
        self.counter = 0

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any]):
        if event.text:
            self.counter += 1
        data['counter_text'] = self.counter
        return await handler(event, data)

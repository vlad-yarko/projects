from abc import ABC, abstractmethod
from typing import Union

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func

from jinja2 import Template

from src.telegram.bot_app.databases.models import MyProduct
from src.telegram.bot_app.databases.requests import orm_get_products


class Search(ABC):
    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    async def search(self):
        pass


class Button(ABC):
    @abstractmethod
    def __init__(self):
        pass


class CallbackButton(Button):
    def __init__(self, text, callback):
        self.text = text
        self.callback = callback
        self.button = InlineKeyboardButton(text=self.text, callback_data=self.callback)


class UrlButton(Button):
    def __init__(self, text, url):
        self.text = text
        self.url = url
        self.button = InlineKeyboardButton(text=self.text, url=self.url)


class Keyboard(ABC):
    def __init__(self, buttons: Union[list[Button] | None] = None):
        self.buttons = buttons

    def keyboard(self):
        keyboard = [[button.button] for button in self.buttons]

        return InlineKeyboardMarkup(
            inline_keyboard=keyboard
        )

    @abstractmethod
    def advanced_keyboard(self, *args):
        pass


class Response(ABC):
    @abstractmethod
    def __init__(self):
        pass


class CallbackResponse(Response):
    def __init__(self, callback: CallbackQuery, text: str, keyboard: Union[Keyboard | None] = None,
                 click_text: str = "",
                 state: Union[FSMContext, None] = None):
        self.callback = callback
        self.keyboard = keyboard
        self.text = text
        self.click_text = click_text
        self.state = state

    async def response(self):
        await self.callback.answer(self.click_text)
        await self.callback.answer(
            text=self.text,
            reply_markup=self.keyboard
        )


class MessageResponse(Response):
    def __init__(self, message: Message, text: str, keyboard: Union[Keyboard | None] = None,
                 state: Union[FSMContext, None] = None):
        self.message = message
        self.keyboard = keyboard
        self.text = text
        self.state = state

    async def response(self):
        await self.message.answer(
            text=self.text,
            reply_markup=self.keyboard
        )


class MessageToResponse:
    def __init__(self, text):
        self.text = text

    def render(self, **kwargs):
        return Template(self.text).render(**kwargs)


def split_data(string: str) -> str:
    return string.split('_')[-1]


def split_prefix(string: str) -> str:
    return string.split('_')[0]


def button_all(prefix: str) -> CallbackButton:
    return CallbackButton(text='all', callback=f'{prefix}_all')


def button_ok(prefix: str) -> CallbackButton:
    return CallbackButton(text='okay', callback=f'{prefix}_okay')


async def get_all_products(state: FSMContext, session: AsyncSession) -> list:
    smtp = list()
    data = await state.get_data()
    category = data['category']
    condition = data['condition']
    brand = data['brand']
    price = data['price']
    discount = data['discount']

    if category:
        smtp.append(MyProduct.category_id.in_(tuple(map(int, category))))
    if condition:
        smtp.append(func.lower(MyProduct.condition).in_(condition))
    if brand:
        smtp.append(MyProduct.brand.in_(brand))
    # if price:
    #     smtp.append()
    # if discount:
    #     smtp.append()

    items = await orm_get_products(smtp, session)
    return items


def sort_keyboard(button: CallbackButton) -> tuple:
    if 'all' or 'okay' in button.text:
        return 1, button.text
    return 0, button.text


def all_button_press(option: list[str], buttons: list[CallbackButton]) -> list[str]:
    for button in buttons:
        button_callback = split_data(button.callback)
        if button_callback not in option:
            option.append(button_callback)
    return option

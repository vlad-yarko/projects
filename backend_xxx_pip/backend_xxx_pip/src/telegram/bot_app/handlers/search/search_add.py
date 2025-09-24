from aiogram.types import Message

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.databases.models import MyProduct
from src.telegram.bot_app.messages.product_m import result
from src.telegram.bot_app.keyboards.inline.product_i import url_button


async def return_search(
        session: AsyncSession,
        message: Message,
        title: str
):
    products = await MyProduct.get_by_title(session, title.lower())
    if products:
        for product in products:
            await message.answer(
                text=result(product),
                reply_markup=url_button(product)
            )
    else:
        await message.answer('No such product')

from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.utils.main_utils import (
    MessageResponse,
    Keyboard,
    UrlButton
)
from src.telegram.bot_app.databases.models import MyProduct
from src.telegram.bot_app.messages.main_text import product_properties_text


class SearchKeyboard(Keyboard):
    async def advanced_keyboard(self):
        pass


class SearchMessageResponse(MessageResponse):
    async def search_active_hand_response(self, session: AsyncSession, title: str) -> None:
        products = await MyProduct.get_by_title(session, title.lower())
        if products:
            for product in products:
                prod = product[0]
                category = product[1]
                self.text = product_properties_text.render(product=prod, category=category)
                await self.message.answer(
                    text=self.text,
                    reply_markup=SearchKeyboard([UrlButton(text='more', url=prod.url)]).keyboard()
                )
        else:
            await self.message.answer('No such product')

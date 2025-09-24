from sqlalchemy.ext.asyncio import AsyncSession

from src.telegram.bot_app.utils.main_utils import (
    CallbackResponse,
    MessageResponse,
    Keyboard,
    CallbackButton,
    button_all,
    button_ok
)
from src.telegram.bot_app.keyboards.inline.filter_inline import (
    brand_buttons,
    brand_button,
    condition_buttons,
    condition_button,
    discount_buttons,
    discount_button,
    category_buttons,
    category_button
)
from src.telegram.bot_app.fsm.main_fsm import (
    FilterState,
    SearchState,
    AdminState
)
from src.telegram.bot_app.databases.requests import (
    orm_find_user,
    orm_register_user,
    orm_all_categories
)


async def register_user(session: AsyncSession, tg_id: int) -> None:
    user = await orm_find_user(session, tg_id)
    if not user:
        await orm_register_user(session, tg_id)


class BaseKeyboard(Keyboard):
    async def advanced_keyboard(self, session: AsyncSession) -> tuple:
        buttons = [CallbackButton(text=category.name, callback='category_' + str(category.id)) for category in
                   await orm_all_categories(session)]
        buttons.append(button_all('category'))
        buttons.append(button_ok('category'))
        self.buttons = buttons
        keyboard = self.keyboard()
        return keyboard, buttons


class BaseCallbackResponse(CallbackResponse):
    # async def products_hand_response(self) -> None:
    #     await self.state.set_state(FilterState.category)
    #     await self.callback.answer(self.click_text)
    #     await self.state.update_data(
    #         category=[],
    #         brand=[],
    #         price=[],
    #         condition=[],
    #         discount=[],
    #         cur_brand=brand_buttons,
    #         cur_category=category_buttons,
    #         cur_condition=condition_buttons,
    #         cur_discount=discount_buttons,
    #         prev_brand=[],
    #         prev_category=[],
    #         prev_discount=[],
    #         prev_condition=[],
    #         category_button=button_all('category'),
    #         discount_button=button_all('discount'),
    #         brand_button=button_all('brand'),
    #         condition_button=button_all('condition')
    #     )
    #     await self.callback.message.answer(
    #         text=self.text,
    #         reply_markup=BaseKeyboard(category_buttons).keyboard()
    #     )

    async def start_search_hand_response(self) -> None:
        await self.state.set_state(SearchState.active)
        await self.callback.message.answer(
            text=self.text
        )

    async def start_filter_hand_response(self) -> None:
        await self.state.set_state(FilterState.active)
        await self.callback.answer(self.click_text)
        await self.state.update_data(
            category=[],
            brand=[],
            price=[],
            condition=[],
            discount=[],
            cur_brand=brand_buttons,
            cur_category=category_buttons,
            cur_condition=condition_buttons,
            cur_discount=discount_buttons,
            prev_brand=[],
            prev_category=[],
            prev_discount=[],
            prev_condition=[],
            category_button=button_all('category'),
            discount_button=button_all('discount'),
            brand_button=button_all('brand'),
            condition_button=button_all('condition')
        )
        await self.callback.message.answer(
            text=self.text,
            reply_markup=self.keyboard
        )


class BaseMessageResponse(MessageResponse):
    async def start_hand_response(self, session: AsyncSession) -> None:
        await register_user(session, self.message.from_user.id)
        await self.response()

    # async def products_hand_response(self) -> None:
    #     await self.state.set_state(FilterState.category)
    #     await self.state.update_data(
    #         category=[],
    #         brand=[],
    #         price=[],
    #         condition=[],
    #         discount=[],
    #         cur_brand=brand_buttons,
    #         cur_category=category_buttons,
    #         cur_condition=condition_buttons,
    #         cur_discount=discount_buttons,
    #         prev_brand=[],
    #         prev_category=[],
    #         prev_discount=[],
    #         prev_condition=[],
    #         category_button=category_button,
    #         discount_button=discount_button,
    #         brand_button=brand_button,
    #         condition_button=condition_button
    #     )
    #     await self.message.answer(
    #         text=self.text,
    #         reply_markup=BaseKeyboard(category_buttons).keyboard()
    #     )

    async def start_search_hand_response(self) -> None:
        await self.state.set_state(SearchState.active)
        await self.message.answer(
            text=self.text
        )

    async def admin_start_hand_response(self) -> None:
        await self.state.set_state(AdminState.active)
        await self.message.answer(
            text=self.text,
            reply_markup=self.keyboard
        )

    async def start_filter_hand_response(self) -> None:
        await self.state.set_state(FilterState.active)
        await self.state.update_data(
            category=[],
            brand=[],
            price=[],
            condition=[],
            discount=[],
            cur_brand=brand_buttons,
            cur_category=category_buttons,
            cur_condition=condition_buttons,
            cur_discount=discount_buttons,
            prev_brand=[],
            prev_category=[],
            prev_discount=[],
            prev_condition=[],
            category_button=category_button,
            discount_button=discount_button,
            brand_button=brand_button,
            condition_button=condition_button
        )
        await self.message.answer(
            text=self.text,
            reply_markup=self.keyboard
        )

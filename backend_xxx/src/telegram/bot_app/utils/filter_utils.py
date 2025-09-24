from aiogram.types import InlineKeyboardMarkup

from src.telegram.bot_app.utils.main_utils import (
    CallbackResponse,
    MessageResponse,
    Keyboard,
    sort_keyboard,
    all_button_press,
    CallbackButton,
    split_data,
    split_prefix
)
from src.telegram.bot_app.fsm.main_fsm import FilterState


class FilterKeyboard(Keyboard):
    def advanced_keyboard(self,
                          prefix,
                          cur_buttons: list[CallbackButton],
                          prev_buttons: list[CallbackButton]) -> InlineKeyboardMarkup:

        add_buttons = list()
        remove_buttons = list()

        for button in cur_buttons:
            if split_data(button.callback) not in ('all', 'okay'):
                add_buttons.append(CallbackButton(text=f'add {button.text}', callback=f'{prefix}_add_{split_data(button.callback)}'))
            else:
                add_buttons.append(button)
        for button in prev_buttons:
            remove_buttons.append(CallbackButton(text=f'remove {button.text}', callback=f'{prefix}_remove_{split_data(button.callback)}'))

        add_buttons = sorted(add_buttons, key=sort_keyboard)
        remove_buttons = sorted(remove_buttons, key=sort_keyboard)
        remove_buttons.extend(add_buttons)

        keyboard = FilterKeyboard(remove_buttons).keyboard()
        return keyboard

    def remove_button_keyboard(self, button: CallbackButton,
                               prefix: str,
                               callback_data: str,
                               cur_buttons: list[CallbackButton],
                               prev_buttons: list[CallbackButton]) -> tuple:
        for b in prev_buttons:
            if b.callback.endswith(callback_data):
                cur_buttons.append(b)
                prev_buttons.remove(b)
                break
        if len(cur_buttons) <= 2:
            cur_buttons.append(button)
        keyboard = self.advanced_keyboard(
            prefix,
            cur_buttons,
            prev_buttons
        )
        return keyboard, cur_buttons, prev_buttons

    def add_button_keyboard(self, button: CallbackButton,
                            prefix: str,
                            callback_data: str,
                            cur_buttons: list[CallbackButton],
                            prev_buttons: list[CallbackButton]) -> tuple:
        for b in cur_buttons:
            if b.callback.endswith(callback_data):
                cur_buttons.remove(b)
                prev_buttons.append(b)
                break
        if len(cur_buttons) <= 2:
            cur_buttons.remove(button)

        keyboard = self.advanced_keyboard(
            prefix,
            cur_buttons,
            prev_buttons
        )
        return keyboard, cur_buttons, prev_buttons

    def filter_all_hand_keyboard(self,
                                 prefix: str,
                                 cur_buttons: list[CallbackButton],
                                 prev_buttons: list[CallbackButton]) -> tuple:
        for b in cur_buttons[:]:
            if 'okay' not in b.callback:
                cur_buttons.remove(b)
                prev_buttons.append(b)
        keyboard = self.advanced_keyboard(
            prefix,
            cur_buttons,
            prev_buttons
        )
        return keyboard, cur_buttons, prev_buttons


class FilterMessageResponse(MessageResponse):
    pass


class FilterCallbackResponse(CallbackResponse):
    async def universal_hand_response(self) -> None:
        prefix = split_data(self.callback.data)
        await self.state.set_state(getattr(FilterState, prefix))
        await self.callback.answer(self.click_text)
        data = await self.state.get_data()
        cur_buttons = data[f'cur_{prefix}']
        prev_buttons = data[f'prev_{prefix}']
        keyboard = FilterKeyboard().advanced_keyboard(prefix, cur_buttons, prev_buttons)
        await self.callback.message.answer(
            self.text,
            reply_markup=keyboard
        )

    async def filter_okay_hand_response(self) -> None:
        await self.state.set_state(FilterState.active)
        await self.callback.answer(self.click_text)
        await self.callback.message.answer(
            text=self.text,
            reply_markup=self.keyboard
        )

    async def add_filter_hand_response(self) -> None:
        await self.callback.answer(self.click_text)
        prefix = split_prefix(self.callback.data)
        callback_data = split_data(self.callback.data)
        data = await self.state.get_data()
        option = data[prefix]
        button = data[f'{prefix}_button']
        cur_buttons = data[f'cur_{prefix}']
        prev_buttons = data[f'prev_{prefix}']
        option.append(callback_data)
        keyboard, c_buttons, p_buttons = FilterKeyboard().add_button_keyboard(button, prefix, callback_data, cur_buttons, prev_buttons)
        updated_data = {
            f'cur_{prefix}': c_buttons,
            f'prev_{prefix}': p_buttons,
            prefix: option
        }
        await self.state.update_data(**updated_data)
        await self.callback.message.answer(
            text=self.text,
            reply_markup=keyboard
        )

    async def remove_filter_hand_response(self) -> None:
        await self.callback.answer(self.click_text)
        prefix = split_prefix(self.callback.data)
        callback_data = split_data(self.callback.data)
        data = await self.state.get_data()
        option = data[prefix]
        button = data[f'{prefix}_button']
        cur_buttons = data[f'cur_{prefix}']
        prev_buttons = data[f'prev_{prefix}']
        option.remove(callback_data)
        keyboard, c_buttons, p_buttons = FilterKeyboard().remove_button_keyboard(button, prefix, callback_data, cur_buttons, prev_buttons)
        updated_data = {
            f'cur_{prefix}': c_buttons,
            f'prev_{prefix}': p_buttons,
            prefix: option
        }
        await self.state.update_data(**updated_data)
        await self.callback.message.answer(
            text=self.text,
            reply_markup=keyboard
        )

    async def filter_all_hand_response(self) -> None:
        await self.callback.answer(self.click_text)
        prefix = split_prefix(self.callback.data)
        data = await self.state.get_data()
        option = data[prefix]
        button = data[f'{prefix}_button']
        cur_buttons = data[f'cur_{prefix}']
        prev_buttons = data[f'prev_{prefix}']
        cur_buttons.remove(button)
        option = all_button_press(option, cur_buttons)
        keyboard, c_buttons, p_buttons = FilterKeyboard().filter_all_hand_keyboard(prefix, cur_buttons, prev_buttons)
        updated_data = {
            f'cur_{prefix}': c_buttons,
            f'prev_{prefix}': p_buttons,
            prefix: option
        }
        await self.state.update_data(**updated_data)
        await self.callback.message.answer(
            text=self.text,
            reply_markup=keyboard
        )


okay_states = [
    FilterState.price,
    FilterState.category,
    FilterState.condition,
    FilterState.brand,
    FilterState.discount
]

add_remove_states = [
    FilterState.category,
    FilterState.condition,
    FilterState.brand,
    FilterState.discount
]


brands = ['adidas',
          'CP COMPANY',
          'nike',
          'stone island',
          'CALVIN KLEIN',
          'MA.STRUM',
          'ALPHA INDUSTRIES',
          'PATAGONIA',
          'MA STRUM',
          'Carhartt',
          'New Balance',
          "Fred Perry",
          "Palm Angels",
          "C.P. Company",
          "C.P.Company",
          "POLO",
          "THE NORTH FACE",
          "ALPHA INDASTRIES PUFFER VEST ",
          'prada']

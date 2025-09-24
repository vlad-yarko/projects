# from sqlalchemy.ext.asyncio import AsyncSession
#
# from src.telegram.bot_app.utils.main_utils import (
#     Keyboard,
#     CallbackButton,
#     UrlButton,
#     CallbackResponse,
#     MessageResponse,
#     split_data,
#     get_all_products,
#     all_button_press
# )
# from src.telegram.bot_app.messages.base_text import products_hand_text
# from src.telegram.bot_app.fsm.main_fsm import FilterState, ProductState
# from src.telegram.bot_app.messages.main_text import product_properties_text
# from src.telegram.bot_app.messages.product_text import (
#     condition_hand_text,
#     brand_hand_text,
#     error_text
# )
#
#
# brands = ['adidas',
#           'CP COMPANY',
#           'nike',
#           'stone island',
#           'CALVIN KLEIN',
#           'MA.STRUM',
#           'ALPHA INDUSTRIES',
#           'PATAGONIA',
#           'MA STRUM',
#           'Carhartt',
#           'New Balance',
#           "Fred Perry",
#           "Palm Angels",
#           "C.P. Company",
#           "C.P.Company",
#           "POLO",
#           "THE NORTH FACE",
#           "ALPHA INDASTRIES PUFFER VEST ",
#           'prada'
# ]
#
#
# class ProductKeyboard(Keyboard):
#     def advanced_keyboard(self, to_remove: str,
#                           cur_buttons: list[CallbackButton],
#                           prev_buttons: list[CallbackButton]) -> tuple:
#         prefix = cur_buttons[0].callback.split('_')[0]
#         if to_remove == 'all':
#             prev_buttons.extend(cur_buttons)
#             cur_buttons.clear()
#             return None, cur_buttons, prev_buttons
#         if to_remove == 'okay':
#             if not prev_buttons:
#                 prev_buttons.extend(cur_buttons)
#                 cur_buttons.clear()
#             return None, cur_buttons, prev_buttons
#         for button in cur_buttons:
#             if button.callback.endswith(to_remove):
#                 cur_buttons.remove(button)
#                 prev_buttons.append(button)
#                 break
#         if len(cur_buttons) <= 2:
#             return None, cur_buttons, prev_buttons
#         # cur_buttons.append(all_button)
#         # cur_buttons.append(ok_button)
#         self.buttons = cur_buttons
#         keyboard = self.keyboard()
#         return keyboard, cur_buttons, prev_buttons
#
#
# class ProductCallbackResponse(CallbackResponse):
#     async def category_hand_response(self) -> None:
#         data = await self.state.get_data()
#         category = data['category']
#         callback_data = split_data(self.callback.data)
#         cur_buttons = data['cur_category']
#         prev_buttons = data['prev_category']
#         keyboard, cur_buttons_new, prev_buttons_new = ProductKeyboard().advanced_keyboard(callback_data, cur_buttons, prev_buttons)
#         await self.state.update_data(cur_category=cur_buttons_new, prev_category=prev_buttons_new)
#         if not keyboard:
#             if callback_data == 'all':
#                 for button in prev_buttons_new:
#                     button_callback = split_data(button.callback)
#                     if button_callback not in category:
#                         category.append(button_callback)
#             condition_keyboard_buttons = data['cur_condition']
#             await self.callback.message.answer(
#                 text=condition_hand_text.render(),
#                 reply_markup=ProductKeyboard(condition_keyboard_buttons).keyboard()
#             )
#             await self.state.set_state(ProductState.condition)
#             return
#         category.append(callback_data)
#         await self.state.update_data(category=category)
#         await self.callback.message.answer(
#             text=products_hand_text.render(),
#             reply_markup=keyboard
#         )
#         await self.callback.answer(self.click_text)
#
#     async def condition_hand_response(self) -> None:
#         data = await self.state.get_data()
#         condition = data['condition']
#         cur_buttons = data['cur_condition']
#         prev_buttons = data['prev_condition']
#         callback_data = split_data(self.callback.data)
#         if callback_data == 'all':
#             prev_buttons.extend(cur_buttons)
#             cur_buttons.clear()
#             condition.append('new')
#             condition.append('used')
#         else:
#             for button in cur_buttons:
#                 if button.callback.endswith(callback_data):
#                     cur_buttons.remove(button)
#                     prev_buttons.append(button)
#                     condition.append(callback_data)
#                     break
#         brand_buttons = data['cur_brand']
#         brand_keyboard = ProductKeyboard(brand_buttons).keyboard()
#         await self.state.update_data(condition=condition, cur_condition=cur_buttons, prev_condition=prev_buttons)
#         await self.state.set_state(ProductState.brand)
#         await self.callback.message.answer(
#             text=brand_hand_text.render(),
#             reply_markup=brand_keyboard
#         )
#         await self.callback.answer(self.click_text)
#
#     async def brand_hand_response(self, session: AsyncSession) -> None:
#         data = await self.state.get_data()
#         callback_data = split_data(self.callback.data)
#         cur_buttons = data['cur_brand']
#         prev_buttons = data['prev_brand']
#         brand = data['brand']
#         await self.callback.answer(self.click_text)
#         keyboard, cur_buttons_new, prev_buttons_new = ProductKeyboard().advanced_keyboard(callback_data, cur_buttons, prev_buttons)
#         await self.state.update_data(cur_brand=cur_buttons_new, prev_brand=prev_buttons_new)
#         if not keyboard:
#             if callback_data == 'all':
#                 brand = all_button_press(brand, prev_buttons_new)
#             await self.state.update_data(brand=brand)
#             items = await get_all_products(self.state, session)
#             if items:
#                 for product in items:
#                     prod = product[0]
#                     category = product[1]
#                     await self.callback.message.answer(
#                         text=product_properties_text.render(product=prod, category=category),
#                         reply_markup=ProductKeyboard([UrlButton('more', prod.url)]).keyboard()
#                     )
#             else:
#                 await self.callback.message.answer(
#                     text=error_text.render(),
#                     reply_markup=start_keyboard
#                 )
#             await self.state.set_state(ProductState.finished)
#             return
#         brand.append(callback_data)
#         await self.state.update_data(brand=brand)
#         await self.callback.message.answer(
#             text=brand_hand_text.render(),
#             reply_markup=keyboard
#         )
#
#
# class ProductMessageResponse(MessageResponse):
#     async def start_filters_hand_response(self) -> None:
#         await self.state.set_state(FilterState.active)
#         await self.message.answer(
#             text=self.text,
#             reply_markup=self.keyboard
#         )
#
#
# start_keyboard = ProductKeyboard(
#     [
#         CallbackButton(text='help', callback='help'),
#         CallbackButton(text='products', callback='products'),
#         CallbackButton(text='search', callback='search')
#     ]
# ).keyboard()

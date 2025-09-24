from aiogram import Router
# from aiogram.filters import Command
# from aiogram.types import CallbackQuery
# from aiogram.fsm.context import FSMContext
#
# from src.telegram.bot_app.fsm.main_fsm import AdminState
# from src.telegram.bot_app.middlewares.main_middlewares import IsAdmin
# from src.telegram.bot_app.filters.main_filter import CallDataEq
# from src.telegram.bot_app.messages.admin_text import mailing_m
# from src.telegram.bot_app.keyboards.inline.admin_inline import mailing_keyboard
#
#
router = Router()
# # router.message.filter(StateFilter(AdminState))
# # router.callback_query.filter(StateFilter(AdminState))
# router.message.middleware(IsAdmin())
# router.callback_query.middleware(IsAdmin())
#
#
# @router.message(Command('admin'))
# async def admin_start_hand(message: Message, state: FSMContext):
#     await BaseMessageResponse(
#         message=message,
#         text=admin_start_hand_text.render(username=message.from_user.username),
#         state=state,
#         keyboard=admin_keyboard
#     ).admin_start_hand_response()
#
#
#
#
# @router.callback_query(CallDataEq('mailing'))
# async def f(callback: CallbackQuery, state: FSMContext):
#     await callback.message.answer(
#         text=mailing_m(),
#         reply_markup=mailing_keyboard
#     )
#     await state.set_state(AdminState.mailing)
#     await callback.answer('Click')
#
#
# @router.callback_query(CallDataEq('mailing_text'))
# async def mailing_text_hand(callback: CallbackQuery):
#     pass
#
#
# @router.callback_query(CallDataEq('mailing_photo'))
# async def mailing_photo_hand(callback: CallbackQuery):
#     pass
#
#
# @router.callback_query(CallDataEq('mailing_media'))
# async def mailing_media_hand(callback: CallbackQuery):
#     pass

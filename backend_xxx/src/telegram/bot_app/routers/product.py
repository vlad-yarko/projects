# from aiogram import Router
# from aiogram.filters import StateFilter, Command
# from aiogram.types import Message, CallbackQuery
# from aiogram.fsm.context import FSMContext
#
# from sqlalchemy.ext.asyncio import AsyncSession
#
# from src.telegram.bot_app.fsm.main_fsm import ProductState
# from src.telegram.bot_app.middlewares.main_middlewares import CreateConnDB
# from src.telegram.bot_app.filters.main_filter import CallDataStarts
# from src.telegram.bot_app.messages.product_text import start_filters_hand_text
# from src.telegram.bot_app.keyboards.inline.product_inline import filter_keyboard
# from src.telegram.bot_app.utils.product_utils import ProductCallbackResponse, ProductMessageResponse
#
#
# router = Router()
# router.message.filter(StateFilter(ProductState))
# router.callback_query.filter(StateFilter(ProductState))
# router.callback_query.middleware(CreateConnDB())
# router.message.middleware(CreateConnDB())
#
#
# @router.callback_query(StateFilter(ProductState.category), CallDataStarts('category_'))
# async def category_hand(callback: CallbackQuery, state: FSMContext):
#     await ProductCallbackResponse(
#         callback=callback,
#         text='',
#         state=state,
#         click_text='Click'
#     ).category_hand_response()
#
#
# @router.callback_query(StateFilter(ProductState.condition), CallDataStarts('condition_'))
# async def condition_hand(callback: CallbackQuery, state: FSMContext):
#     await ProductCallbackResponse(
#         callback=callback,
#         text='',
#         state=state,
#         click_text='Click'
#     ).condition_hand_response()
#
#
# @router.callback_query(StateFilter(ProductState.brand), CallDataStarts('brand_'))
# async def brand_hand(callback: CallbackQuery, state: FSMContext, session: AsyncSession):
#     await ProductCallbackResponse(
#         callback=callback,
#         text='',
#         state=state,
#         click_text='Click'
#     ).brand_hand_response(session)
#
#
# @router.message(Command('filter'), StateFilter(ProductState.finished))
# async def start_filters_hand(message: Message, state: FSMContext):
#     await ProductMessageResponse(
#         message=message,
#         text=start_filters_hand_text.render(),
#         state=state,
#         keyboard=filter_keyboard
#     ).start_filters_hand_response()

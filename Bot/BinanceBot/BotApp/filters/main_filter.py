from aiogram.filters import Filter
from aiogram.types import CallbackQuery


# Filter example
# class CallDataEq(Filter):
#     def __init__(self, data):
#         self.data = data
#
#     async def __call__(self, callback: CallbackQuery):
#         return callback.data == self.data

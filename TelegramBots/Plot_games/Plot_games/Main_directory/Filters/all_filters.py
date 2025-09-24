from aiogram.filters import Filter, StateFilter
from aiogram.types import CallbackQuery, Message
from Main_directory.Handlers.command_handlers import languages_users
from aiogram.fsm.context import FSMContext


class CallEq(Filter):
    def __init__(self, word):
        self.word = word

    async def __call__(self, callback: CallbackQuery):
        return self.word == callback.data


class CallEqM(Filter):
    def __init__(self, *args):
        self.args = args

    async def __call__(self, callback: CallbackQuery):
        return callback.data in self.args


class LanEq(Filter):
    def __init__(self, language):
        self.language = language

    async def __call__(self, message: Message):
        return self.language == languages_users[message.from_user.id]


class States(Filter):
    def __init__(self, class_fsm):
        self.class_fsm = class_fsm

    async def __call__(self, message: Message, state: FSMContext):
        current_state = await state.get_state()
        return any([StateFilter(None), current_state in self.class_fsm.all_actions])
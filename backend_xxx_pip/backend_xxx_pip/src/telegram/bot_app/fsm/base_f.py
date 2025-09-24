from aiogram.fsm.state import StatesGroup, State


class SearchState(StatesGroup):
    active = State()


class ProductState(StatesGroup):
    category = State()
    condition = State()
    brand = State()


class AdminState(StatesGroup):
    active = State()
    mailing = State()

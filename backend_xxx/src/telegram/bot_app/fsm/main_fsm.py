from aiogram.fsm.state import StatesGroup, State


class SearchState(StatesGroup):
    active = State()


# class ProductState(StatesGroup):
#     category = State()
#     condition = State()
#     brand = State()
#     finished = State()


class AdminState(StatesGroup):
    active = State()
    mailing = State()


class FilterState(StatesGroup):
    active = State()
    category = State()
    condition = State()
    brand = State()
    discount = State()
    price = State()
    finished = State()


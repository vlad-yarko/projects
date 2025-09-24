from aiogram import Router, F, Bot
from aiogram_python_hub_studio.My_middlewares.db_mid import CreateSessionDB
from aiogram_python_hub_studio.Databases.engine import async_session
from aiogram.filters import Command, StateFilter
from aiogram.types import Message, CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram_python_hub_studio.Databases.models import InfoUser
from aiogram_python_hub_studio.Databases.requests import write_user_to_db, return_all_users, is_user_registered, orm_is_admin, orm_add_admin, orm_del_admin, orm_change_username, orm_is_super_admin, orm_all_admins, orm_is_adm, orm_inl_edit_un
from aiogram_python_hub_studio.Bottomns.inline import add_admin_inline
from aiogram_python_hub_studio.My_middlewares.db_mid import IsAdmin, IsSuperAdmin
from aiogram_python_hub_studio.Bottomns.inline import inline_edit_admin

router = Router()
router.message.middleware(CreateSessionDB(async_session))

super_admin = Router()
super_admin.message.outer_middleware(IsSuperAdmin(async_session))
super_admin.callback_query.outer_middleware(IsSuperAdmin(async_session))

start_admin_router = Router()

start_admin_router.message.middleware(CreateSessionDB(async_session))


@router.message(Command('start'))
async def start_bot(message: Message, session: AsyncSession):
    await write_user_to_db(message, session)
    await message.answer('Hello')


@super_admin.message(Command('s_admin'))
async def admin(message: Message):
    await message.answer('Hello boss, what do you want to do?', reply_markup=add_admin_inline)
    await message.delete()


@super_admin.callback_query(F.data == 'all_admins')
async def show_all_admins(callback: CallbackQuery, session: AsyncSession):
    result = await orm_all_admins(session)
    for ad in result:
        await callback.message.answer(f"{ad.username} is admin with {ad.tg_id} id", reply_markup=inline_edit_admin(ad.tg_id))
    await callback.answer()
    
    
@super_admin.callback_query(F.data.startswith('del-admin'))
async def inl_del_admin(callback: CallbackQuery, session: AsyncSession, bot: Bot):
    admin_id = str(callback.data.split('_')[-1])
    await orm_del_admin(session, admin_id)
    await callback.message.answer(f"{admin_id} was reduced successfully")
    await bot.send_message(admin_id, f'Your rights were reduced')
    await callback.answer()


class InlEditAd(StatesGroup):
    username = State()


@super_admin.callback_query(F.data.startswith('edit-admin'))
async def inl_edit_admin(callback: CallbackQuery, state: FSMContext):
    t_id = str(callback.data.split('_')[-1])
    await callback.message.answer(f'Enter new username for {t_id}')
    await state.set_state(InlEditAd.username)
    await state.update_data(t_id=t_id)
    await callback.answer()


@super_admin.message(StateFilter(InlEditAd.username), F.text)
async def inl_edit_username(message: Message, state: FSMContext, session: AsyncSession, bot: Bot):
    data = await state.get_data()
    await state.clear()
    id = data['t_id']
    new_username = message.text
    await orm_inl_edit_un(session, id, new_username)
    await message.answer(f'You changed username of admin {id} on @{new_username} successfully')
    await bot.send_message(id, f'{message.from_user.id} changed your username on {new_username}')


class AddAdmin(StatesGroup):
    id = State()
    username = State()


class DeleteAdmin(StatesGroup):
    id = State()


class EditAdmin(StatesGroup):
    tg_id = State()
    new_username = State()


@super_admin.callback_query(F.data == 'delete_admin')
async def del_admin(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer('Enter the id of admin to delete ')
    await callback.answer()
    await state.set_state(DeleteAdmin.id)


@super_admin.callback_query(F.data == 'edit_admin')
async def edit_admins(callback: CallbackQuery, state: FSMContext, session: AsyncSession):
    await state.set_state(EditAdmin.tg_id)
    await callback.message.answer('Enter id of admin to edit his username')
    await callback.answer()


@super_admin.message(StateFilter(EditAdmin.tg_id), F.text)
async def edit_id(message: Message, state: FSMContext, session: AsyncSession):
    if await orm_is_admin(session, message.text):
        await state.update_data(id=message.text)
        await state.set_state(EditAdmin.new_username)
        await message.answer('Enter new username for admin')
    else:
        await message.answer(f'No such admin as {message.text}')
        await state.clear()


@super_admin.message(StateFilter(EditAdmin.new_username))
async def edit_username(message: Message, state: FSMContext, session: AsyncSession, bot: Bot):
    data = await state.get_data()
    await orm_change_username(session, data['id'], message.text)
    await message.answer(f'You changed username of admin {data['id']} successfully')
    await bot.send_message(data['id'], f"{message.from_user.username} changed your username on @{message.text}")
    await state.clear()


@super_admin.message(StateFilter(DeleteAdmin.id), F.text)
async def del_with_id(message: Message, state: FSMContext, session: AsyncSession, bot: Bot):
    user = await orm_is_admin(session, message.text)
    if user:
        username = await orm_del_admin(session, message.text)
        await message.answer(f'You reduced rights of {username} successfully')
        await bot.send_message(message.text, f'@{message.from_user.username} reduced your rights')
    else:
        await message.answer('Not found user')
    await state.clear()


@super_admin.callback_query(F.data == 'new_admin')
async def add_admin(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer('Enter tg id of the new admin')
    await callback.answer()
    await state.set_state(AddAdmin.id)


@super_admin.message(F.text, StateFilter(AddAdmin.id))
async def tg_id(message: Message, state: FSMContext, session: AsyncSession):
    if not await orm_is_adm(session, message.text):
        await state.update_data(id=message.text)
        await message.answer('Enter username of the new admin')
        await state.set_state(AddAdmin.username)
    else:
        await message.answer(f'Admin {message.text} is already exist')
        await state.clear()


@super_admin.message(F.text, StateFilter(AddAdmin.username))
async def add_username(message: Message, state: FSMContext, session: AsyncSession, bot: Bot):
    await state.update_data(username=message.text)
    data = await state.get_data()
    await state.clear()
    await orm_add_admin(session, data['id'], data['username'])
    await message.answer(f'You added @{data['username']} like admin')
    await bot.send_message(data['id'], f"@{message.from_user.username} made you admin")


@super_admin.message(Command('all_users'))
async def all_users(message: Message, session: AsyncSession):
    await message.answer(await return_all_users(session))


class Passport(StatesGroup):
    name = State()
    surname = State()
    patronymic = State()
    photo = State()


@super_admin.message(StateFilter(None), Command('register'))
async def start_bio(message: Message, state: FSMContext, session):
    user = await is_user_registered(session, str(message.from_user.id))
    if user:
        await message.answer_photo(user.proto,
            caption=f"""
You are already registered
Your name: {user.surname} {user.name} {user.patronymic}
""")

    else:
        await state.set_state(Passport.name)
        await state.update_data(
            username=message.from_user.username,
            tg_id=message.from_user.id
        )
        await message.answer('Enter your name')


@super_admin.message(StateFilter(Passport.name), F.text)
async def name(message: Message, state: FSMContext):
    await state.update_data(
        name=message.text
    )
    await message.answer('Enter your surname')
    await state.set_state(Passport.surname)


@super_admin.message(StateFilter(Passport.surname), F.text)
async def surname(message: Message, state: FSMContext):
    await state.update_data(
        surname=message.text
    )
    await message.answer("Enter your patronymic")
    await state.set_state(Passport.patronymic)


@super_admin.message(StateFilter(Passport.patronymic), F.text)
async def patronymic(message: Message, state: FSMContext):
    await state.update_data(
        patronymic=message.text
    )
    await message.answer('Send me your photo')
    await state.set_state(Passport.photo)


@super_admin.message(StateFilter(Passport.photo), F.photo)
async def load_data(message: Message, state: FSMContext, session: AsyncSession):
    await state.update_data(
        photo=message.photo[-1].file_id
    )
    data = await state.get_data()
    await state.clear()
    table = InfoUser(
        tg_id=data['tg_id'],
        username=data['username'],
        name=data['name'],
        surname=data['surname'],
        patronymic=data['patronymic'],
        proto=data['photo']
    )
    session.add(table)
    await session.commit()
    await message.answer('You did register successfully')


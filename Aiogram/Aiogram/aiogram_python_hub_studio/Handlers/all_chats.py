from aiogram_python_hub_studio.Fil.all_filters import MyFilter, ContainsLow, IsAdmin
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from aiogram import Router, F, Bot
from aiogram.filters import Command, or_f, StateFilter
from aiogram_python_hub_studio.Bottomns import no_inline, inline
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext

router1 = Router()
router1.message.filter()

router2 = Router()
router2.message.filter()

admin_router = Router()
admin_router.message.filter(IsAdmin())

fsm_router = Router()

callback_router = Router()


@admin_router.message(Command('admin'))
async def for_administrators(message: Message):
    await message.answer('You are admin!')


@router1.message(Command('admin'))
async def create_administrators(message: Message, bot: Bot):
    all_admins = await bot.get_chat_administrators(message.chat.id)
    all_admins_id = [admin.user.id for admin in all_admins]
    bot.all_administrators = all_admins_id
    if message.from_user.id in bot.all_administrators:
        await message.reply('You are new admin!')


@router1.message(Command('start'))
async def start(message: Message):
    await message.reply("""
||YEAHHH||
*LOLO*
                                """, reply_markup=no_inline.all_buttons, parse_mode='MarkdownV2')


@router1.message(Command('inline_keyboard'))
async def my_inline_keyboard(message: Message):
    await message.answer('Below you can see your inline keyboard', reply_markup=inline.inline_keyboard)


class Passport(StatesGroup):
    first_name = State()
    last_name = State()
    patronymic = State()
    face_photo = State()

    all_states = [
        'Passport:first_name',
        'Passport:last_name',
        'Passport:patronymic',
        'Passport:face_photo'
    ]

    all_states_text = [
        'Enter your first name, please',
        'Enter your last name, please',
        'Enter your patronymic, please',
        'Send me photo of your face, please'
    ]


@fsm_router.message(StateFilter('*'), Command('quit'))
async def quit_machine(message: Message, state: FSMContext):
    await state.clear()
    await message.answer('Machine finished')


@fsm_router.message(StateFilter('*'), Command('back'))
async def back_step(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if str(current_state) in Passport.all_states[1:ф]:
        ind_state = Passport.all_states.index(str(current_state))
        previous_state = Passport.all_states[ind_state - 1]
        await state.set_state(previous_state)
        await message.answer(Passport.all_states_text[ind_state - 1])
    elif str(current_state) == Passport.all_states[0]:
        await message.answer(f"""
You can not return
{Passport.all_states_text[0]}
""")
    else:
        await message.answer('Incorrect action')


@router1.message(Command('bio'))
async def cmd_b(message: Message, state: FSMContext):
    await message.answer('Enter your first name, please')
    await state.set_state(Passport.first_name)


@router1.message(or_f(F.text == 'Uncrowned king', F.text == 'My name is Drago'))
async def good_message(message: Message):
    await message.reply('You are so cool', reply_markup=ReplyKeyboardRemove())


@router1.message(Command('help'))
async def help_user(message: Message):
    await message.answer('I can not help you now but I will soon!')


@router1.message(F.text, ContainsLow('good'))
@router1.message(or_f(F.text.lower() == 'hello', F.text == 'f'))
async def greeting(message: Message):
    await message.reply("Hello lil bro")


@router1.message(Command('all_commands'))
async def all_commands(message: Message):
    await message.reply("""
These commands are good for you:
/start
/help
/all_commands
    """)


@router1.message(F.text)
async def all_messages(message: Message):
    await message.answer(message.text)


@router1.message(F.photo)
async def answer_photo(message: Message):
    await message.answer_photo(message.photo[-1].file_id, caption=message.caption,
                               show_caption_above_media=True,
                               reply_markup=no_inline.all_buttons)


@router2.edited_message(or_f(F.text.lower().contains('bo'), F.text.lower().contains('sinn')))
@router2.message(or_f(F.text.lower().contains('bo'), F.text.lower().contains('sinn')))
async def block_message(message: Message):
    await message.answer('There is no evil')
    await message.delete()


@router2.message(F.photo)
async def photos(message: Message):
    await message.answer('Good photo')


@fsm_router.message(StateFilter(Passport.first_name), F.text)
async def f_n(message: Message, state: FSMContext):
    await state.update_data(user_first_name=message.text)
    await message.answer('Enter your last name, please')
    await state.set_state(Passport.last_name)


@fsm_router.message(StateFilter(Passport.last_name), F.text)
async def l_n(message: Message, state: FSMContext):
    await state.update_data(user_last_name=message.text)
    await message.answer('Enter your patronymic, please')
    await state.set_state(Passport.patronymic)


@fsm_router.message(StateFilter(Passport.patronymic), F.text)
async def p(message: Message, state: FSMContext):
    await state.update_data(user_patronymic=message.text)
    await message.answer('Send me photo of your face, please')
    await state.set_state(Passport.face_photo)


@fsm_router.message(StateFilter(Passport.face_photo), F.photo)
async def f_p(message: Message, state: FSMContext):
    await state.update_data(user_photo=message.photo[-1].file_id)
    await message.answer('Your bio in processing...')
    data = await state.get_data()
    await message.answer_photo(data['user_photo'],
                               caption=f"""
Your name is {data['user_first_name']} {data['user_last_name']} {data['user_patronymic']}
Your photo:
""", show_caption_above_media=True)
    await state.clear()




@callback_router.callback_query(F.data.startswith('button_'))
async def all_callbacks(callback: CallbackQuery):
    await callback.message.answer(callback.data.split('_')[-1])
    await callback.answer()


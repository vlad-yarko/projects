from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

inline_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='Smooth button', callback_data='button_1'),
            InlineKeyboardButton(text='Smooth button', callback_data='button_2')
        ],
        [
            InlineKeyboardButton(text='Link', callback_data='url', url='https://www.notion.so/class-InlineKeyboardButton-1404ec8e1dca801381dfddf0fc4661cc'),
            InlineKeyboardButton(text='My creator', url='t.me/TIGeR9999999999999')
        ]
    ]
)


creator = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='show creator', url='t.me/TIGeR9999999999999')
        ]
    ]
)


add_admin_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='add new admin', callback_data='new_admin')
        ],
        [
            InlineKeyboardButton(text='delete admin', callback_data='delete_admin')
        ],
        [
            InlineKeyboardButton(text='edit admin', callback_data='edit_admin')
        ],
        [
            InlineKeyboardButton(text='see all admins', callback_data='all_admins')
        ]
    ]
)


def inline_edit_admin(tg_id: str):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text='Reduce admin', callback_data=f'del-admin_{tg_id}')
            ],
            [
                InlineKeyboardButton(text='Edit admin', callback_data=f'edit-admin_{tg_id}')
            ]
        ]
    )
@start_admin_router.message(Command('admin'))
async def admin(message: Message, session):
    user = await orm_is_admin(session, str(message.from_user.id))
    if user:
        await message.answer('You are admin, so you can do some actions', reply_markup=add_admin_inline)
    else:
        if message.chat.type == 'group' or message.chat.type == 'supergroup':
            data = await message.chat.get_administrators()
            good_data = [user.user.id for user in data]
            if message.from_user.id in good_data:
                await orm_add_admin(session, message.from_user.id, message.from_user.username)
                await message.answer('You are new admin')
            else:
                await message.answer('You are not admin')
        else:
            await message.answer('You are not admin, but you can go to group and to find out further or ask admin about it')
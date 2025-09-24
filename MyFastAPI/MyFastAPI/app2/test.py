@router.get('/all')
async def get_all_accounts(session: Session):
    users = await session.execute(select(User))
    users_d = dict()
    for user in users.scalars():
        users_d[user.id] = {}
        users_d[user.id]['name'] = user.name
        users_d[user.id]['email'] = user.email
    return users_d


@router.delete('/delete')
async def delete_account_hand(id: Annotated[int, Query(..., title='ID')], session: Session):
    is_user = await session.execute(select(User).where(User.id == id))
    if is_user.scalar():
        await session.execute(delete(User).where(User.id == id))
        await session.commit()
        return {'message': 'Success'}
    raise HTTPException(status_code=422, detail='Invalid user id')
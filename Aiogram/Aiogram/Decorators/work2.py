import asyncio


async def out(t_out):
    s = 0
    while s <= t_out:
        await asyncio.sleep(1)
        s += 1
    else:
        raise 'Time out'


def timeout(t_to_out=1):
    def decorator(func):
        async def wrapper():
            async with asyncio.TaskGroup() as tg:
                tg.create_task(func())
                tg.create_task(out(t_to_out))
        return wrapper
    return decorator


@timeout(t_to_out=2)
async def my_greet():
    await asyncio.sleep(1)
    return 'Hello world'


asyncio.run(my_greet())
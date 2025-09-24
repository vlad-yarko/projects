import asyncio


async def my_async_function():
    await asyncio.sleep(1)
    return "Результат"


a = my_async_function()



async def awaited(corutine):
    await corutine


print(asyncio.run(awaited(a)))
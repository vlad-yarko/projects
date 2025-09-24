import asyncio


async def print1():
    await asyncio.sleep(5)
    print(1)


async def lala():
    await asyncio.sleep(2)
    print('YEEEEPPPP')


async def main():
    async with asyncio.TaskGroup() as tg:
        tg.create_task(print1())
        tg.create_task(lala())
        tg.create_task(print1())


asyncio.run(main())
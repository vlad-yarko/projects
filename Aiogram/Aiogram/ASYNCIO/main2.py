import asyncio


async def do_something(sec):
    await asyncio.sleep(sec)
    print('YEP:', sec)


async def print1(sec):
    await asyncio.sleep(sec)
    print(sec)
    await do_something(sec)


async def main():
    async with asyncio.TaskGroup() as tg:
        for i in range(1, 31):
            tg.create_task(print1(i))


asyncio.run(main())
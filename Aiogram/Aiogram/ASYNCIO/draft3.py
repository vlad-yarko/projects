import asyncio


async def more_sex():
    await asyncio.sleep(1)
    return 'sex'


async def more_tits():
    await asyncio.sleep(1)
    return 'tits'


async def main():
    async with asyncio.TaskGroup() as tg:
        for i in range(1, 50):
            res1 = tg.create_task(more_sex())
            res2 = tg.create_task(more_tits())
            print(res1)
            print(res2)

asyncio.run(main())
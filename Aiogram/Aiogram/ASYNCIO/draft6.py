import asyncio
import time


async def more_sex():
    await asyncio.sleep(1)
    return 'sex'


async def more_tits():
    await asyncio.sleep(1)
    return 'tits'


async def main():
    results = []
    async with asyncio.TaskGroup() as tg:
        for _ in range(1, 50):
            res1 = tg.create_task(more_sex())
            res2 = tg.create_task(more_tits())
            results.append(res1)
            results.append(res2)

    # Після виходу з TaskGroup усі задачі завершені, тому можна отримати результати
    for task in results:
        print(await task)
        time.sleep(1)


asyncio.run(main())

import asyncio


async def print1():
    await asyncio.sleep(5)
    print(1)


async def main():
    all_tasks = [print1() for i in range(3)]
    await asyncio.gather(*all_tasks)


asyncio.run(main())
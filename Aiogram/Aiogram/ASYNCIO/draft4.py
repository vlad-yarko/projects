import asyncio


async def print1():
    await asyncio.sleep(5)
    print(1)


async def main():
    async with asyncio.TaskGroup() as fg:
        fg.create_task(print1())
        fg.create_task(print1())
        fg.create_task(print1())


asyncio.run(main())
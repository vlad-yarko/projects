import asyncio


async def print1():
    print(1)


async def inp():
    await asyncio.sleep(10)
    return 2


async def print2():
    print(4)


async def print3():
    await asyncio.sleep(5)
    print(3)


async def main():
    task1 = asyncio.create_task(print1())
    task2 = asyncio.create_task(inp())
    task3 = asyncio.create_task(print2())
    task4 = asyncio.create_task(print3())

    print(type(task4))

    await task1
    await task2
    await task3
    await task4


print(asyncio.run(main()))
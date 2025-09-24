import asyncio


async def more_sex(num):
    await asyncio.sleep(1)
    print('Sex' * num)


async def more_tits(num):
    await asyncio.sleep(1)
    print('Tits' * num)


async def massage(sec):
    await asyncio.sleep(sec)
    print('Massage was sent')


async def main():
    for i in range(1, 50):
        await asyncio.gather(more_sex(i), more_tits(i), massage(i))


asyncio.run(main())
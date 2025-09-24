import asyncio
from random import randint
from time import time


def files():
    return ['fasfda', 'fsafdaf', 'safsadf', 'dsfadfad', 'afasdfa', 'fasfsadfas', 'fdsafsaas', 'fasd', 'sffda', 'dfsa', 'fasf', 'fdasfa']


async def download(file):
    expected_time_to_download = randint(1, 4)
    await asyncio.sleep(expected_time_to_download)
    print(f'file {file} was downloaded successfully by {expected_time_to_download} seconds')


async def main():
    async with asyncio.TaskGroup() as tg:
        all_files = files()
        for f in all_files:
            tg.create_task(download(f))


start = time()
asyncio.run(main())
print(time() - start)
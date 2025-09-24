import asyncio
from random import randint
from time import time


def api():
    return ['fasfda', 'fsafdaf', 'safsadf', 'dsfadfad', 'afasdfa', 'fasfsadfas', 'fdsafsaas', 'fasd', 'sffda', 'dfsa', 'fasf', 'fdasfa']


# Simulation of work with api
async def request(req):
    get = randint(1, 4)
    await asyncio.sleep(get)
    print(f'Request to {req} completed successfully by {get} seconds')


async def main():
    async with asyncio.TaskGroup() as tg:
        requests = api()
        for r in requests:
            tg.create_task(request(r))


start = time()
asyncio.run(main())
print(time() - start)
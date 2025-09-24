from random import randint
from time import time
import asyncio

tasks = ['fasfda', 'safsadf', 'dsfadfad', 'afasdfa', 'fasfsadfas', 'fdsafsaas', 'fasd', 'sffda', 'dfsa', 'fasf', 'fdasfa', 'fsafdaf']
done_tasks = []


async def perform_tasks(task):
    t = randint(1, 7)
    await asyncio.sleep(t)
    done_tasks.append(task)


async def print_status(task, num_of):
    print(f'Завдання {num_of} почалось виконуватися...')
    tm = 0
    while task not in done_tasks:
        await asyncio.sleep(1)
        tm += 1
        print(f'Завдання {num_of} виконується {tm} секунд...\n')
    else:
        print(f'Завдання {num_of} завершено за {tm} секунд.')


async def main():
    async with asyncio.TaskGroup() as tg:
        for num, task in enumerate(tasks, start=1):
            tg.create_task(perform_tasks(task))
            tg.create_task(print_status(task, num))


start = time()
asyncio.run(main())
print(time() - start)

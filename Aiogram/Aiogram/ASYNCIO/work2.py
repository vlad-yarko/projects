import asyncio
from random import randint
from time import time, sleep


def api():
    return ['fasfda', 'fsafdaf', 'safsadf', 'dsfadfad', 'afasdfa', 'fasfsadfas', 'fdsafsaas', 'fasd', 'sffda', 'dfsa', 'fasf', 'fdasfa']


# Simulation of work with api
def request(req):
    get = randint(1, 4)
    sleep(get)
    print(f'Request to {req} completed successfully by {get} seconds')


def main():
    requests = api()
    for r in requests:
        request(r)


start = time()
main()
print(time() - start)
from aiohttp import ClientSession
from asyncio import gather, run


async def simple_get(url, params: dict | None = None):
    async with ClientSession() as session:
        if params:
            async with session.get(url=url, params=params) as response:
                if response.status == 200:
                    return await response.text()
                return response.status
        else:
            async with session.get(url=url) as response:
                if response.status == 200:
                    return response.content
                return await response.text()


# urls = (
#     'http://127.0.0.1:8000/html',
#     'http://127.0.0.1:8000/html'
# )


async def main():
    # tasks = (simple_get(url) for url in urls)
    # results = await gather(*tasks)
    # for result in results:
    #     print(result)
    #     print('-------------------')
    result = await gather(simple_get(url='http://127.0.0.1:8000/html', params={'mode': 'dark'}))
    for res in result:
        print(result)


run(main())
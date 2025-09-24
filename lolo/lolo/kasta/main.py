import asyncio
from aiohttp import ClientSession


BASE_URL = "https://hub.kasta.ua/api/"


async def fetch_products():
    async with ClientSession(base_url=BASE_URL) as session:
        async with session.get(
                url="products/list"
            ) as response:
            content = await response.text()
            print(content)
            # content = content.encode("utf-8").decode('utf-8')
            # with open('content.txt', 'w', encoding='utf-8') as file:
            #     file.write(content)
            


asyncio.run(fetch_products())

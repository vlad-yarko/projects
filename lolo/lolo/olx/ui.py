import asyncio
from aiohttp import ClientSession


BASE_URL = "https://www.olx.ua/"
# https://www.olx.ua/uk/


async def fetch_product():
    async with ClientSession(base_url=BASE_URL) as session:
        async with session.get(
                url="d/uk/"
            ) as response:
            content = await response.text()
            print(content)
            # content = content.encode("utf-8").decode('utf-8')
            # with open('content.txt', 'w', encoding='utf-8') as file:
            #     file.write(content)
            
            
async def fetch_products(query: str):
    async with ClientSession(base_url=BASE_URL) as session:
        async with session.get(
                url=f"uk/list/q-{query}"
            ) as response:
            content = await response.text()
            print(content)


# asyncio.run(fetch())

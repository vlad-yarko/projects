import asyncio
from aiohttp import ClientSession


BASE_URL = "https://www.olx.ua/"
#

async def fetch():
    async with ClientSession(base_url=BASE_URL) as session:
        async with session.get(
                url="d/uk/obyavlenie/orignaln-krosvki-hoka-44-rozmr-IDWBbY6.html"
            ) as response:
            content = (await response.text())
            content = content.encode("utf-8").decode('utf-8')
            with open('content.txt', 'w', encoding='utf-8') as file:
                file.write(content)


asyncio.run(fetch())

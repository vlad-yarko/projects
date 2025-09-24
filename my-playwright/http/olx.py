import json
import asyncio

from aiohttp import ClientSession


products_url = "https://www.olx.ua/api/v1g?offset=80&limit=40&query=кросівки&filter_refiners=spell_checker&sl=1925341e352x7518fba1"


async def products():
    async with ClientSession() as session:
        async with session.get(
            url=products_url
        ) as response:
            print(response.status)
            data = await response.json()
            with open("products.json", "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)


product_url = ""


async def product():
    async with ClientSession() as session:
        async with session.get(
            url=product_url
        ) as response:
            print(response.status)
            # data = await response.json()
            # with open("product.json", "w", encoding="utf-8") as file:
            #     json.dump(data, file, ensure_ascii=False, indent=4)


asyncio.run(products())
# asyncio.run(product())
